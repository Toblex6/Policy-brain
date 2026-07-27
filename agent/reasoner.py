"""
PolicyBrain — core reasoning engine.

Given a set of plain-English financial policies and an incoming event
(e.g. a usage-based API/service cost), this asks an LLM (Groq) to decide
whether and how to act, and to explain itself.

This is the one piece of PolicyBrain that is fully real today. Wallet
execution (Circle Agent Stack / App Kits / Arc) is stubbed in
agent/executor.py and will be wired in for the final submission.

Usage:
    export GROQ_API_KEY=your_key_here
    python reasoner.py
"""

import os
import json
from groq import Groq

# --- Config -----------------------------------------------------------

MODEL = "llama-3.3-70b-versatile"

# Example policies — in the real product these are user-editable, stored
# per business/freelancer, and passed in as plain text exactly like this.
DEFAULT_POLICIES = [
    "Never let daily spend on AI/API tools exceed $20.",
    "Settle usage-based costs as soon as accumulated usage crosses $2, "
    "instead of waiting for a large bill.",
    "If a single settlement would push today's total spend over the daily "
    "cap, do not pay automatically — flag for manual approval instead.",
]

SYSTEM_PROMPT = """You are PolicyBrain, an autonomous financial decision \
agent. You are given a list of financial policies (plain English) and one \
incoming event. Decide the correct action strictly by applying the \
policies to the event — do not invent new rules.

Respond ONLY with valid JSON in this exact shape:
{
  "action": "pay" | "hold" | "flag_for_approval",
  "amount_usdc": <number>,
  "confidence": <0-100 integer>,
  "reasoning": "<one or two sentences citing which policy drove the decision>"
}
"""


def decide(event: dict, policies: list[str] | None = None) -> dict:
    """Run one PolicyBrain decision cycle for a single event."""
    policies = policies or DEFAULT_POLICIES
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    user_prompt = (
        "POLICIES:\n"
        + "\n".join(f"- {p}" for p in policies)
        + "\n\nEVENT:\n"
        + json.dumps(event, indent=2)
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    # Sample event: accumulated Groq API usage just crossed $2.10
    sample_event = {
        "type": "usage_cost_threshold_crossed",
        "vendor": "Groq",
        "accumulated_usage_usd": 2.10,
        "today_total_spend_usd": 6.40,
    }

    decision = decide(sample_event)
    print(json.dumps(decision, indent=2))
