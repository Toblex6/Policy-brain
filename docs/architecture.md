# PolicyBrain — Architecture

## Flow

```
 Event source                Reasoning engine              Execution layer
 (usage metering,     -->    (Groq LLM +           -->     (Circle Agent Stack,
  invoices, etc.)            plain-English policies)         App Kits Send,
       |                            |                        USDC on Arc)
       |                            v
       |                     Decision JSON:
       |                     { action, amount,
       |                       confidence,
       |                       reasoning }
       v                            |
  Dashboard  <------------------------------------------------
  - Live event feed
  - Active policies (plain English)
  - Decision log (action, confidence, "why" explanation)
  - Wallet / treasury balance (via Unified Balance)
```

## Why this shape

**The reasoning engine is intentionally just an LLM call, not a rules
compiler.** Policies are passed as plain text directly in the prompt
alongside the event; the model applies them and returns a structured
decision via JSON mode. This keeps the "policy interpretation" honest —
there's no hidden rule-parsing layer pretending to be more deterministic
than it is — and it's genuinely reliable to demo because the output
schema is fixed and validated.

**Execution is a separate, swappable layer.** `executor.py` is stubbed
for Checkpoint 2 so the reasoning loop can be demoed end-to-end without
requiring live testnet wallet setup first. Swapping the stub for a real
Circle Agent Stack call does not change anything upstream of it.

**Scope discipline:** the live demo focuses on one event type — usage-based
API/service cost crossing a threshold — because it's the cleanest fit for
Arc's nanopayments story and the easiest to trigger convincingly in a
live demo. Other event types (invoices, subscriptions, payroll) are shown
as seeded historical ledger entries to demonstrate the reasoning engine
generalizes, without taking on the integration risk of wiring every event
source live before the deadline.

## Components

- `agent/reasoner.py` — policy + event → decision (working)
- `agent/executor.py` — decision → onchain USDC settlement (stubbed, to be wired to Circle Agent Stack)
- `docs/architecture.md` — this file
- Dashboard (not yet in repo) — will live under `dashboard/`
