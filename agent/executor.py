"""
PolicyBrain — execution layer (STUB for Checkpoint 2).

This is where a PolicyBrain decision ("pay", amount, vendor) gets turned
into a real USDC settlement on Arc via Circle's Agent Stack / App Kits
(Send + Unified Balance).

Not wired to real infrastructure yet — this file exists to show the
intended integration point and interface. For the final submission this
will call Circle's Agent Stack SDK to:
  1. Read the agent wallet's current Unified Balance
  2. Execute a Send transaction in USDC to the vendor's wallet
  3. Return the onchain tx reference for the audit log

For now it simulates settlement so the reasoning loop (reasoner.py) can
be demoed end-to-end.
"""

from datetime import datetime, timezone


def execute_payment(decision: dict, vendor: str) -> dict:
    """Simulate executing a PolicyBrain decision. Real Arc/Agent Stack
    call replaces this body for the final submission."""
    if decision["action"] != "pay":
        return {
            "status": "not_executed",
            "reason": f"action was '{decision['action']}', not 'pay'",
        }

    # --- TODO (final submission): replace with real Agent Stack call ---
    # tx = agent_stack.send(
    #     to=vendor_wallet_address,
    #     amount_usdc=decision["amount_usdc"],
    #     network="arc",
    # )

    return {
        "status": "settled_simulated",
        "vendor": vendor,
        "amount_usdc": decision["amount_usdc"],
        "confidence": decision["confidence"],
        "reasoning": decision["reasoning"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tx_ref": "SIMULATED-NOT-ONCHAIN-YET",
    }
