"""STEP 5: join the ML model, RAG and the language model (notebook Steps 12 and 16).

Run:  python step_5_assistant.py      (needs the OpenAI key)
Test this file before starting the app: if it works here, only the screen is left.
"""
from openai import OpenAI

from config import CHAT_MODEL, PRICE_INPUT, PRICE_OUTPUT, get_api_key
from step_2_ml_model import load_model, predict_risk
from step_3_vector_store import get_collection, retrieve
from step_4_prompts import ESCALATION_RULES, SYSTEM_PROMPT, build_user_prompt


def ask_luna(client, system_prompt, user_prompt):
    """Send both prompts to the model. Return the text and the cost."""
    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},    # the rules
            {"role": "user", "content": user_prompt},        # the task
        ],
        reasoning_effort="none",         # no extra thinking tokens
        max_completion_tokens=500,       # a safety limit on the length (and the cost)
    )
    usage = response.usage
    cost = (usage.prompt_tokens * PRICE_INPUT + usage.completion_tokens * PRICE_OUTPUT) / 1_000_000
    return response.choices[0].message.content, cost


def support_assistant(client, model, collection, ticket):
    """The complete project for one ticket."""
    chance, level = predict_risk(model, ticket)                                       # 1. ML model
    found, search_cost = retrieve(client, collection, ticket["description"])          # 2. RAG search
    rule = ESCALATION_RULES[level]                                                    # 3. Rule
    user_prompt = build_user_prompt(ticket, chance, level, rule, found)               # 4. User prompt
    plan, answer_cost = ask_luna(client, SYSTEM_PROMPT, user_prompt)                  # 5. Answer

    return {
        "chance": chance, "level": level, "found": found, "plan": plan,
        "system_prompt": SYSTEM_PROMPT, "user_prompt": user_prompt,
        "cost": search_cost + answer_cost,
    }


if __name__ == "__main__":
    openai_client = OpenAI(api_key=get_api_key())
    test_ticket = {
        "description": "Orders page shows errors. The log says too many connections to the orders database.",
        "category": "database", "priority": 2, "affected_users": 180,
        "open_tickets_in_queue": 42, "engineer_experience_years": 3, "is_weekend": 1,
    }
    result = support_assistant(openai_client, load_model(), get_collection(openai_client), test_ticket)
    print(f"Risk: {result['chance']:.0%} ({result['level']})")
    print("Sources:", sorted({item["source"] for item in result["found"]}))
    print("\n" + result["plan"])
