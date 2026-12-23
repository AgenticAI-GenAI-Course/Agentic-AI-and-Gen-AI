"""Settings used by every other file. Change the model names and folders here, in one place."""
import os
from pathlib import Path

# The folder that holds this file. Building every path from it means the app works
# on your laptop and on Streamlit Cloud, whatever folder it is started from.
APP_FOLDER = Path(__file__).parent

DATA_FILE = APP_FOLDER / "data" / "tickets.csv"
DOCUMENTS_FOLDER = APP_FOLDER / "documents"
MODEL_FILE = APP_FOLDER / "models" / "sla_model.joblib"
CHROMA_FOLDER = APP_FOLDER / "chroma_db"

# Low-cost OpenAI models
CHAT_MODEL = "gpt-6-luna"                     # writes the action plan
EMBEDDING_MODEL = "text-embedding-3-small"    # turns text into vectors

# Prices in US dollars per 1 million tokens (checked December 2026; confirm on the pricing page)
PRICE_INPUT = 0.10
PRICE_OUTPUT = 0.50
PRICE_EMBEDDING = 0.02


def get_api_key():
    """Read the OpenAI key from Streamlit secrets, or from an environment variable."""
    try:
        import streamlit as st
        return st.secrets["OPENAI_API_KEY"]
    except Exception:                          # no secrets file, or the key is not in it
        return os.getenv("OPENAI_API_KEY")
