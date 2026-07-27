# PolicyBrain

**An autonomous financial decision agent for AI-native businesses and freelancers, built on Arc.**

Built for Circle's *Build Programmable Money on Arc* hackathon — Agentic Economy track.

## The problem

AI agents can already recommend financial decisions. They can't yet safely
*own and execute* a financial policy on their own. Existing automation
(Zapier, cron jobs, "if invoice arrives then pay") can't reason about
context — it can't judge whether a vendor is trusted, whether paying now
would blow a budget, or which of two competing policies should win.

## What PolicyBrain does

Users define their financial policies in **plain English** — not config,
not rules-engine syntax:

> "Never let daily spend on AI/API tools exceed $20."
> "Settle usage-based costs as soon as accumulated usage crosses $2."

When a real financial event happens (starting with usage-based API/service
costs — a direct fit for Arc's nanopayments model), PolicyBrain's
reasoning engine weighs the event against the policies and decides://
**pay, hold, or flag for approval** — with a confidence score and a
plain-language explanation for every decision. Approved payments settle
autonomously in USDC on Arc.

No chatbot interface. No manual approval per transaction. Just a quiet,
accountable financial agent with a full audit trail.

## Why Arc

- **Arc** — USDC-native settlement, sub-second finality, is the execution
  layer every decision resolves to.
- **USDC** — the entire treasury and payment currency.
- **Agent Stack** — the agent's wallet and onchain action interface.
- **Circle Wallets** — holds the treasury being managed.
- **App Kits (Send, Unified Balance)** — executes payments and reads
  live treasury balance to feed policy decisions.
- **Nanopayments** — the core demo scenario: settling small, frequent,
  usage-based costs autonomously instead of batching into a monthly bill.

## Status (Checkpoint 2)

| Component | Status |
|---|---|
| Policy + event reasoning engine (Groq LLM) | **Working** — see `agent/reasoner.py` |
| Decision output (action, amount, confidence, reasoning) | **Working** |
| Payment execution on Arc (Agent Stack / App Kits) | Stubbed, simulated — see `agent/executor.py` |
| Dashboard (live event feed, policies, decision log) | In progress |
| Live demo trigger (real usage-based event) | In progress |

We deliberately did not force in App Kits' Bridge/Swap, Circle Contracts,
or Paymaster — they don't serve this product's actual use case, and we'd
rather integrate fewer sponsor tools meaningfully than many superficially.

## Try the reasoning engine

```bash
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
python agent/reasoner.py
```

This runs one full decision cycle against a sample event and prints the
agent's decision, confidence, and reasoning as JSON.

## Architecture

See [`docs/architecture.md`](docs/architecture.md).

## Roadmap to final submission (Aug 9)

1. Wire `executor.py` to Circle Agent Stack for real USDC settlement on Arc testnet.
2. Build the live event source for usage-based costs (metering real API calls).
3. Build the dashboard: live event feed, active policies, decision log with confidence + explanation, wallet balance.
4. Seed historical ledger entries for additional event types (invoices, subscriptions) to show the reasoning engine generalizes beyond the live demo case.
5. Record 3-minute demo video + finalize deck.
