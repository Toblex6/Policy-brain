// Vercel serverless function: /api/decide
// Wraps the PolicyBrain reasoning engine (same logic as agent/reasoner.py,
// ported to JS so it can run as a zero-dependency-deploy Vercel function).

const MODEL = "llama-3.3-70b-versatile";

const DEFAULT_POLICIES = [
  "Never let daily spend on AI/API tools exceed $20.",
  "Settle usage-based costs as soon as accumulated usage crosses $2, instead of waiting for a large bill.",
  "If a single settlement would push today's total spend over the daily cap, do not pay automatically — flag for manual approval instead.",
];

const SYSTEM_PROMPT = `You are PolicyBrain, an autonomous financial decision agent. You are given a list of financial policies (plain English) and one incoming event. Decide the correct action strictly by applying the policies to the event — do not invent new rules.

Respond ONLY with valid JSON in this exact shape:
{
  "action": "pay" | "hold" | "flag_for_approval",
  "amount_usdc": <number>,
  "confidence": <0-100 integer>,
  "reasoning": "<one or two sentences citing which policy drove the decision>"
}`;

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    return res.status(405).json({ error: "POST only" });
  }

  const { event, policies } = req.body || {};
  if (!event) {
    return res.status(400).json({ error: "Missing 'event' in request body" });
  }

  const activePolicies = policies && policies.length ? policies : DEFAULT_POLICIES;

  const userPrompt =
    "POLICIES:\n" +
    activePolicies.map((p) => `- ${p}`).join("\n") +
    "\n\nEVENT:\n" +
    JSON.stringify(event, null, 2);

  try {
    const groqRes = await fetch("https://api.groq.com/openai/v1/chat/completions", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${process.env.GROQ_API_KEY}`,
      },
      body: JSON.stringify({
        model: MODEL,
        messages: [
          { role: "system", content: SYSTEM_PROMPT },
          { role: "user", content: userPrompt },
        ],
        temperature: 0,
        response_format: { type: "json_object" },
      }),
    });

    if (!groqRes.ok) {
      const errText = await groqRes.text();
      return res.status(502).json({ error: "Groq API error", detail: errText });
    }

    const data = await groqRes.json();
    const decision = JSON.parse(data.choices[0].message.content);

    // Simulated settlement layer — same honest framing as Checkpoint 2.
    // Real submission note: this is where Circle Agent Stack / App Kits
    // Send would execute the actual USDC transfer on Arc.
    const settlement =
      decision.action === "pay"
        ? {
            status: "settled_simulated",
            tx_ref: "SIMULATED-NOT-ONCHAIN-YET",
            timestamp: new Date().toISOString(),
          }
        : { status: "not_executed", reason: `action was '${decision.action}'` };

    return res.status(200).json({ decision, settlement });
  } catch (err) {
    return res.status(500).json({ error: "Server error", detail: String(err) });
  }
}
