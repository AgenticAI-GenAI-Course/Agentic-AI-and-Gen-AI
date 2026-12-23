"""STEP 3: chunk, embed, store in ChromaDB, and retrieve (notebook Steps 6 to 10).

Run:      python step_3_vector_store.py      (needs the OpenAI key)
Needs:    documents/*.txt
Creates:  chroma_db/   (the vector database)
"""
import chromadb
from openai import OpenAI

from config import (CHROMA_FOLDER, DOCUMENTS_FOLDER, EMBEDDING_MODEL,
                    PRICE_EMBEDDING, get_api_key)

COLLECTION_NAME = "support_documents"


def load_chunks():
    """Read every text file and cut it into chunks: one paragraph = one chunk."""
    chunks = []
    for file in sorted(DOCUMENTS_FOLDER.glob("*.txt")):
        title = file.stem.replace("_", " ")                  # Disk_Space_Guide -> Disk Space Guide
        text = file.read_text(encoding="utf-8")
        for paragraph in text.strip().split("\n\n"):         # a blank line separates paragraphs
            chunks.append({"source": title, "text": f"{title}: {paragraph.strip()}"})
    return chunks


def embed(client, texts):
    """Turn a list of texts into embedding vectors. Return the vectors and the cost."""
    response = client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    cost = response.usage.total_tokens / 1_000_000 * PRICE_EMBEDDING
    return [item.embedding for item in response.data], cost


def get_collection(client):
    """Open the vector database. Build it when it is missing or the documents have changed."""
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_FOLDER))
    chunks = load_chunks()
    texts = [chunk["text"] for chunk in chunks]

    existing = [c.name for c in chroma_client.list_collections()]
    if COLLECTION_NAME in existing:
        collection = chroma_client.get_collection(COLLECTION_NAME, embedding_function=None)
        if sorted(collection.get()["documents"]) == sorted(texts):
            return collection                                # nothing changed, so no API call
        chroma_client.delete_collection(COLLECTION_NAME)     # the documents changed: build again

    vectors, _ = embed(client, texts)       # create the vectors first, then the collection
    collection = chroma_client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,                             # we create the vectors ourselves
        configuration={"hnsw": {"space": "cosine"}},         # compare with cosine distance
    )
    collection.add(
        ids=[f"chunk_{i}" for i in range(len(chunks))],
        embeddings=vectors,
        documents=texts,
        metadatas=[{"source": chunk["source"]} for chunk in chunks],
    )
    return collection


def retrieve(client, collection, question, top_k=3):
    """Return the top_k chunks closest in meaning to the question, and the cost."""
    question_vector, cost = embed(client, [question])
    answer = collection.query(
        query_embeddings=question_vector,
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    found = []
    for text, metadata, distance in zip(answer["documents"][0], answer["metadatas"][0],
                                        answer["distances"][0]):
        found.append({"source": metadata["source"], "text": text,
                      "similarity": round(1 - distance, 3)})      # closer to 1 = better match
    return found, cost


if __name__ == "__main__":
    openai_client = OpenAI(api_key=get_api_key())
    store = get_collection(openai_client)
    print("Chunks stored in ChromaDB:", store.count())

    test_question = "The database has too many connections"
    print("Test question:", test_question)
    for item in retrieve(openai_client, store, test_question)[0]:
        print(f"  {item['similarity']}  {item['source']}")
