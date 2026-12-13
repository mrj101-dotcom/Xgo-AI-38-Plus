# Gemini 3.8 Flash — Specs for Xgo AI 3.8 Plus

**Checked: December 2026. Model names and prices change — check
Google's own docs before relying on these numbers.**

## The model

- **Default model:** `gemini-3.8-flash`
- **Pro option:** `gemini-3-pro`
- **Family:** Gemini 3 — the latest Gemini family as of December 2026.
- **There is no Gemini 5.** As of December 2026 the latest Gemini is
  the Gemini 3 family (3.8 Flash / 3 Pro). Any product claiming
  "Gemini 5" is wrong — this pack does not claim it.

## Gemini 3.8 Flash specs

- **Released:** 2 September 2026 (generally available, not preview).
- **Context window:** 1,048,576 tokens (about 1 million) input.
- **Max output:** 64,000 tokens.
- **Input:** text, image, audio, and video.
- **Output:** text.
- **Pricing (API):** introductory **$0.75 per 1M input tokens** and
  **$3.75 per 1M output tokens**, rising to **$1.50 / $7.50**
  respectively once the promotion expires on **31 December 2026**.
- **Speed:** about 300 tokens per second output in independent
  measurement at launch (Artificial Analysis) — speed varies with
  load, prompt, and settings; this pack makes no speed promise.

## Gemini 3 Pro specs (pro option)

- **Context window:** 2 million tokens for paid customers.
- **Pricing (API):** $1.25 per 1M input tokens, $5.00 per 1M output tokens.
- **Use it when:** the task needs the longest context or the
  strongest reasoning, and the buyer is happy to pay more per token.

## How to get a key

1. Go to Google AI Studio: https://aistudio.google.com
2. Sign in with the buyer's own Google account.
3. Create an API key (free to create).
4. Set it in the buyer's own terminal — never in chat, never in a
   public file, never in source code:
   ```bash
   export GEMINI_API_KEY="your-own-key"
   python3 garland-38-plus.py --gemini
   ```
5. Gemini usage is billed by Google to the buyer's own account,
   at Google's prices above. This pack includes no usage.

## Endpoint used by this pack

```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent
Header: x-goog-api-key: <buyer's own key>
Body:   {"contents": [{"role": "user", "parts": [{"text": "..."}]}], "generationConfig": {"temperature": 0.7}}
```

## Honest limits

- This pack is a **starter that talks to Gemini** — it is not Gemini,
  and it does not claim to beat Gemini, or any frontier model, on
  capability, model size, or scale.
- Gemini's answers are the model's answers, not Xgo's. They can
  be wrong, invented, or out of date — always check names, prices,
  dates, and promises before sending anything.
- Live mode needs internet, a Google account, and a key. Offline
  demo mode needs none of those, and gives canned replies only.
