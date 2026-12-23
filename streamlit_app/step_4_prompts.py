"""STEP 4: the system prompt, the user prompt and the escalation rules (notebook Steps 11, 14, 15).

SYSTEM PROMPT: the rules. Written once by us. The same for every ticket.
USER PROMPT:   the task. Built by the code again for every ticket.
"""

SYSTEM_PROMPT = """You are an IT support assistant at NorthPeak Retail.
Write a short action plan for the engineer, in plain text, with these three headings:
Risk, Steps to fix, Who to inform.
Take the steps only from the context. Do not change the risk numbers or the escalation rule.
If the context does not cover the problem, write under Steps to fix: No matching document found.
Keep it under 150 words."""

# The ML risk level decides which rule applies
ESCALATION_RULES = {
    "HIGH": "Assign a senior engineer now, inform the duty manager, and update the users every 30 minutes.",
    "MEDIUM": "Ask the team lead to review the ticket within 1 hour, and update the users every 2 hours.",
    "LOW": "Follow the normal queue. No escalation is needed.",
}


def build_user_prompt(ticket, chance, level, rule, found):
    """Join the ticket, the ML result, the rule and the retrieved chunks into one text."""
    context = "\n\n".join(item["text"] for item in found)

    # ticket        -> typed by the person in the app
    # chance, level -> from the ML model (step 2)
    # rule          -> from ESCALATION_RULES above
    # context       -> from ChromaDB (step 3)
    return f"""Ticket: {ticket['description']}
Affected users: {ticket['affected_users']}

Chance of missing the SLA (from our ML model): {chance:.0%}
Risk level: {level}
Escalation rule: {rule}

Context from the support documents:
{context}"""


if __name__ == "__main__":
    # Run "python step_4_prompts.py" to see both prompts. No key is needed.
    example_ticket = {"description": "The orders database has too many connections.",
                      "affected_users": 180}
    example_chunks = [{"text": "(the chunks from ChromaDB appear here)"}]
    print("=== SYSTEM PROMPT ===")
    print(SYSTEM_PROMPT)
    print("\n=== USER PROMPT ===")
    print(build_user_prompt(example_ticket, 0.92, "HIGH", ESCALATION_RULES["HIGH"], example_chunks))
