# Smart IT Support Assistant: Streamlit app

This folder turns the notebook [Project_ML_and_RAG_Smart_IT_Support_Assistant.ipynb](../Project_ML_and_RAG_Smart_IT_Support_Assistant.ipynb) into a web app. A machine learning model predicts the risk of an IT ticket, RAG finds the fix in the support documents (stored in ChromaDB), and `gpt-6-luna` writes the action plan.

The company, the tickets and the documents are fictional.

## The files, step by step

Read them in this order. Each file does the job of one part of the notebook.

| Step | File | Notebook steps | What it does |
|---|---|---|---|
| Setup | `config.py` | Setup | Model names, folders, prices, and reading the API key |
| 1 | `step_1_create_data.py` | 1 | Creates `data/tickets.csv` |
| 2 | `step_2_ml_model.py` | 2 to 5 | Trains the model, saves it, predicts the risk |
| 3 | `step_3_vector_store.py` | 6 to 10 | Chunks the documents, creates the embedding vectors, stores them in ChromaDB, retrieves |
| 4 | `step_4_prompts.py` | 11, 14, 15 | The system prompt, the user prompt and the escalation rules |
| 5 | `step_5_assistant.py` | 12, 16 | Joins the ML model, RAG and the language model |
| 6 | `app.py` | New | The Streamlit screen |

Other files:

| File or folder | Purpose |
|---|---|
| `documents/` | The support documents, one text file each |
| `requirements.txt` | The libraries that the app needs |
| `.streamlit/secrets.toml.example` | Shows where the API key goes |
| `.gitignore` | Stops the real key and the generated files from being uploaded |
| `models/`, `chroma_db/` | Created by the code. They are not in GitHub |

## Part A: Run the app on your laptop

You need Python 3.12 or newer and an OpenAI API key.

**1. Get the code.** On the GitHub page of the repository, click **Code > Download ZIP** and extract it. Open a terminal inside the `streamlit_app` folder.

**2. Create a virtual environment and switch it on.**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the libraries.**

```bash
pip install -r requirements.txt
```

**4. Add your key.** In the `.streamlit` folder, copy `secrets.toml.example`, name the copy `secrets.toml`, and paste your key into it:

```toml
OPENAI_API_KEY = "paste-your-key-here"
```

**5. Run the steps one at a time.** Each file can run on its own, so you can check every step before moving to the next.

```bash
python step_1_create_data.py
python step_2_ml_model.py
python step_3_vector_store.py
python step_4_prompts.py
python step_5_assistant.py
```

**6. Start the app.**

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`. Press `Ctrl + C` in the terminal to stop it.

## Part B: Deploy on Streamlit Community Cloud (free)

**1. Put the code in your own GitHub account.** Streamlit asks for admin permission on the repository, so learners cannot deploy directly from the course repository. If you own the repository, skip this step. Everyone else: click **Fork** at the top of the course repository to get your own copy.

**2. Check that the key is not on GitHub.** `secrets.toml` must not appear in your repository. Only `secrets.toml.example` should be there.

**3. Sign in** at [share.streamlit.io](https://share.streamlit.io) with your GitHub account.

**4. Create the app.** Click **Create app**, say that you already have an app, and fill in:

| Field | Value |
|---|---|
| Repository | `your-github-name/Agentic-AI-and-Gen-AI` |
| Branch | `main` |
| Main file path | `streamlit_app/app.py` |
| App URL | Any free name you like |

**5. Open Advanced settings.** Choose Python **3.12**. In the **Secrets** box, paste this line with your real key, then click **Save**:

```toml
OPENAI_API_KEY = "paste-your-key-here"
```

**6. Click Deploy.** The first start takes a few minutes, because the libraries are installed, the model is trained and the vector database is built.

**7. Test the app** with the three examples in the list.

### After the deployment

- **To update the app:** push a change to GitHub. Streamlit picks it up by itself.
- **To change the key:** open the app settings and edit **Secrets**.
- **The app sleeps** after 12 hours without visitors. Anyone who opens it can wake it up.

## Before you share the link

A public app uses **your** OpenAI key for every visitor. Protect your budget:

1. Set a low monthly budget in your OpenAI account, and check the usage page.
2. Keep the limit of 20 requests per visit (`MAX_REQUESTS` in `app.py`). A visitor can reset it by reloading the page, so it is not a full protection.
3. For a class demo, open **App settings > Sharing** and allow only the people you invite.
4. Do not enter personal or confidential data. The text is sent to OpenAI.

## Common problems

| Message | What to do |
|---|---|
| `OPENAI_API_KEY was not found` | Add the key to `.streamlit/secrets.toml` (laptop) or to **Secrets** (cloud) |
| `AuthenticationError` | The key is wrong or was deleted. Create a new one |
| `RateLimitError` | The account has no credit, or there were too many requests. Check the billing page |
| `ModuleNotFoundError` | On a laptop, switch on the virtual environment and run step 3 again. In the cloud, check that `requirements.txt` is in the `streamlit_app` folder |
| `Activate.ps1 cannot be loaded` | Run `Set-ExecutionPolicy -Scope Process Bypass` in the same PowerShell window, then try again |

## Make it your own

1. Add a text file to `documents/`, with a blank line between paragraphs. The app rebuilds the vector database the next time it starts.
2. Change the rules in `SYSTEM_PROMPT` (`step_4_prompts.py`) and see how the answer changes.
3. Replace `data/tickets.csv` with your own ticket history. Keep the same column names, then run `step_2_ml_model.py`.
