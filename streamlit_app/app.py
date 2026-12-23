"""STEP 6: the Streamlit screen.

Run:  streamlit run app.py

Streamlit runs this file from top to bottom every time the user clicks something.
"""
import streamlit as st
from openai import OpenAI, OpenAIError

from config import get_api_key
from step_2_ml_model import load_model
from step_3_vector_store import get_collection
from step_5_assistant import support_assistant

MAX_REQUESTS = 20      # requests allowed per visit, to protect your OpenAI budget

# ---------------------------------------------------------------
# 1. Page title
# ---------------------------------------------------------------
st.set_page_config(page_title="Smart IT Support Assistant", layout="wide")
st.title("Smart IT Support Assistant")
st.write("A machine learning model predicts the risk, RAG finds the fix, "
         "and a language model writes the action plan.")

# ---------------------------------------------------------------
# 2. Check the key
# ---------------------------------------------------------------
api_key = get_api_key()
if not api_key:
    st.error("OPENAI_API_KEY was not found. Add it to the app secrets (see README.md).")
    st.stop()


# ---------------------------------------------------------------
# 3. Load the model and the vector database only once
# ---------------------------------------------------------------
# cache_resource keeps the result in memory. Without it, Streamlit would load everything
# again on every click.
@st.cache_resource(show_spinner="Preparing the ML model and the vector database...")
def load_everything(_api_key):
    client = OpenAI(api_key=_api_key)
    return client, load_model(), get_collection(client)


try:
    client, model, collection = load_everything(api_key)
except OpenAIError as error:
    st.error(f"OpenAI could not be reached while building the vector database: {type(error).__name__}. "
             "Check the key and the billing of your OpenAI account.")
    st.stop()

# ---------------------------------------------------------------
# 4. The form
# ---------------------------------------------------------------
# Each example: description, category, priority, users, queue, experience, weekend
examples = {
    "Database: too many connections":
        ("Orders page shows errors. The log says too many connections to the orders database.",
         "database", 2, 180, 42, 3, True),
    "Network: VPN error 809":
        ("Remote staff cannot connect to the VPN. They see error 809.",
         "network", 1, 140, 30, 5, False),
    "Access: account locked":
        ("User typed the wrong password several times and the account is locked.",
         "access", 4, 1, 8, 6, False),
    "Write my own": ("", "application", 3, 10, 20, 5, False),
}
categories = ["network", "database", "server", "access", "application"]
priorities = [1, 2, 3, 4]

choice = st.selectbox("Start from an example", list(examples))
text_0, category_0, priority_0, users_0, queue_0, experience_0, weekend_0 = examples[choice]

# Nothing is sent until the button is clicked, because the inputs are inside a form.
# The form name contains the example, and so do the keys of the boxes. That is how the
# boxes refill with new values when another example is chosen.
with st.form(f"form_{choice}"):
    description = st.text_area("Describe the problem", value=text_0, max_chars=600,
                               key=f"text_{choice}")
    left, middle, right = st.columns(3)
    with left:
        category = st.selectbox("Category", categories, index=categories.index(category_0),
                                key=f"category_{choice}")
        priority = st.selectbox("Priority (1 = most urgent)", priorities,
                                index=priorities.index(priority_0), key=f"priority_{choice}")
    with middle:
        affected_users = st.number_input("Affected users", min_value=1, max_value=300,
                                         value=users_0, key=f"users_{choice}")
        queue = st.number_input("Open tickets in the queue", min_value=0, max_value=60,
                                value=queue_0, key=f"queue_{choice}")
    with right:
        experience = st.number_input("Engineer experience (years)", min_value=0, max_value=12,
                                     value=experience_0, key=f"experience_{choice}")
        weekend = st.checkbox("It is the weekend", value=weekend_0, key=f"weekend_{choice}")
    submitted = st.form_submit_button("Create action plan", type="primary")

# ---------------------------------------------------------------
# 5. Run the project and show the result
# ---------------------------------------------------------------
if submitted:
    used = st.session_state.get("requests_used", 0)      # remembered while the page is open

    if not description.strip():
        st.warning("Please describe the problem first.")
        st.stop()
    if used >= MAX_REQUESTS:
        st.warning("You have reached the limit for this visit.")
        st.stop()

    ticket = {
        "description": description.strip(), "category": category, "priority": priority,
        "affected_users": affected_users, "open_tickets_in_queue": queue,
        "engineer_experience_years": experience, "is_weekend": int(weekend),
    }

    try:
        with st.spinner("Predicting the risk and searching the documents..."):
            result = support_assistant(client, model, collection, ticket)
    except OpenAIError as error:
        st.error(f"The OpenAI request failed: {type(error).__name__}. Please try again in a minute.")
        st.stop()
    st.session_state["requests_used"] = used + 1

    first, second = st.columns([1, 2])
    with first:
        st.subheader("ML prediction")
        st.metric("Chance of missing the SLA", f"{result['chance']:.0%}")
        st.write(f"Risk level: **{result['level']}**")
        st.subheader("Documents used")
        for source in dict.fromkeys(item["source"] for item in result["found"]):    # no repeats
            st.write("-", source)
    with second:
        st.subheader("Action plan")
        st.text(result["plan"])       # st.text shows the answer as plain text

    # Show what happened inside, which is useful for learning and for a demo
    st.subheader("How this answer was made")
    with st.expander("1. Chunks retrieved from ChromaDB"):
        st.dataframe(result["found"], width="stretch")
    with st.expander("2. System prompt (the fixed rules)"):
        st.code(result["system_prompt"], language=None, wrap_lines=True)
    with st.expander("3. User prompt (ticket + ML result + rule + chunks)"):
        st.code(result["user_prompt"], language=None, wrap_lines=True)
    st.caption(f"Estimated cost of this request: ${result['cost']:.6f}. "
               "Read the plan carefully before acting on it. The ticket data and documents are fictional.")
