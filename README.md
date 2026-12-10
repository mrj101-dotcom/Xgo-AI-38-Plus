# Garland AI 3.8 Plus — Premium AI Assistant Starter

**By Joel Garland — Garland AI**
**Price: US$99, one-off. Version 1.0.0.**
**Included:** `garland-38-plus.py` + `README.md` + `API.md` + `GEMINI.md` + `config.example.json`

## What it is

A premium personal AI assistant starter, built on Google **Gemini 3.8 Flash**.
It runs in two modes:

1. **Offline demo mode (default)** — canned replies, no key, no network.
   The banner says "offline demo mode" so nobody is misled. Replies are
   instant. Try it with no account and no key:
   ```bash
   python3 garland-38-plus.py
   python3 garland-38-plus.py --demo
   ```
2. **Live mode — Gemini 3.8 Flash (hosted)**, with YOUR key from
   Google AI Studio:
   ```bash
   export GEMINI_API_KEY="your-own-key"
   python3 garland-38-plus.py --gemini
   python3 garland-38-plus.py --gemini --model gemini-3.8-flash
   python3 garland-38-plus.py --gemini --model gemini-3-pro
   ```

## Try it

```bash
python3 garland-38-plus.py --demo
python3 garland-38-plus.py --version
python3 garland-38-plus.py --help
python3 garland-38-plus.py --message "hello" --quad
python3 garland-38-plus.py --file notes.txt
python3 garland-38-plus.py --gemini --message "explain this simply"
```

## Features

- **--quad** — Quad mode: in offline demo mode, one question gets
  4 canned perspectives (plan, list, draft, explain). In live mode
  it is still ONE model call. It does NOT make the model 4x faster
  or 4x smarter, and it does not run 4 models at once.
- **--file FILE** — Summarise a text file. Offline mode gives a canned
  summary note (counts + preview, and says plainly it is not a real
  summary). Live mode sends the file text to Gemini 3.8 Flash.
  Use `--message` with `--file` to ask a different question about
  the file instead of summarising it.
- **--temperature N** — Creativity, 0.0–2.0 (default 0.7).
  Lower = more focused, higher = more varied.
- **--history-limit N** — Conversation history kept, 2–100 (default 20).
- **--timeout N** — Request timeout in seconds (default 60).
  Connection timeout is always 10s. Offline mode is instant.
- **--model NAME** — Default `gemini-3.8-flash`. Pro option: `gemini-3-pro`.
- **--api-key KEY** — Or set `GEMINI_API_KEY`. Never put a real key
  in source code.
- **--config PATH** — Optional JSON config file (default `config.json`
  if present). Copy `config.example.json` to `config.json` and fill
  in your own key — and keep `config.json` private, on your own computer.
- Interactive chat: `/help`, `/clear`, `/quit`. History is in-session
  only — nothing is saved to disk.

## Buyer needs

- Python 3 and the `requests` library (`pip install requests`).
  Standard library only, apart from `requests`.
- A web browser is not needed — this is a command-line tool.
- To go live: their own Google account, their own Gemini API key
  from Google AI Studio (free to create), and their own Gemini usage,
  billed by Google to their account at Google's prices (see GEMINI.md).

## Why 3.8 Plus is premium

- Gemini 3.8 Flash as the default model — 1M-token context window,
  64K-token output, multimodal text / image / audio / video input.
- Quad mode, file summarising, temperature and history controls in one file.
- Clean, readable, standard-library Python (plus `requests` only).
- One-off price, no subscription. The buyer keeps the files.

## Honest limits

- This is a **starter template, not Google Gemini**. It does NOT claim
  to beat Gemini, or any frontier model, on capability, model size,
  or scale. It talks to Gemini 3.8 Flash when the buyer supplies
  their own key.
- **No Gemini API key, Google account, or Gemini usage is included.**
  Live answers are billed by Google to the buyer's own account.
  There is no Gemini 5 — as of December 2026 the latest Gemini is
  the Gemini 3 family (3.8 Flash / 3 Pro). See GEMINI.md.
- Offline demo mode is canned replies only — it cannot answer real
  questions. It is useful for trying the format, and it is instant.
- It does not send files, ask for passwords, make purchases, move
  money, or access email / calendar / accounts.
- No guarantee of sales, income, or results. Buyers must test
  everything with sample data first.
- The buyer may use it in their own business, but may not resell
  the pack itself as their own work.

## Future-proofing

- Standard-library Python plus `requests` only; `VERSION = "1.0.0"`,
  `--version` prints it. No pinned, exotic dependencies.
- The Gemini endpoint, model, and key are all in one place
  (`GEMINI_BASE_URL`, `DEFAULT_GEMINI_MODEL`, `GEMINI_API_KEY`),
  so a model change is a one-line edit. See GEMINI.md for the
  current specs — check Google's docs before changing models,
  because model names and prices change.
- Bad config values warn and fall back to safe defaults instead
  of crashing. Bad API responses (401 / 403 / 400 / timeout /
  connection error) return a clear error, not a crash.
