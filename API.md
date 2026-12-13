# Xgo AI 3.8 Plus — API

## The one API it uses

Google Gemini API — `POST /v1beta/models/{model}:generateContent`

- **Base URL:** `https://generativelanguage.googleapis.com/v1beta`
- **Default model:** `gemini-3.8-flash`
- **Pro option:** `gemini-3-pro`
- **Auth:** API key in the `x-goog-api-key` header. The key comes
  from the `GEMINI_API_KEY` environment variable, `--api-key`, or
  `config.json`. No key is included in this pack.
- **Request body:** `{"contents": [...], "generationConfig": {"temperature": ...}}`
  — a contents list (roles `user` / `model`), not a messages list.
- **Response:** `candidates[0].content.parts[0].text`

See `GEMINI.md` for the full Gemini 3.8 Flash specs, pricing, and
how to get a key from Google AI Studio.

## Local / offline — no API at all

Offline demo mode makes **no network calls**. It uses built-in
canned replies only, and it is instant. That is the default mode:
run `python3 garland-38-plus.py` with no key and no `--gemini`
flag, and nothing leaves the computer.

## Command-line interface

```
python3 garland-38-plus.py [--gemini] [--model NAME] [--api-key KEY]
    [--temperature N] [--history-limit N] [--timeout N]
    [--file PATH] [--message TEXT] [--quad] [--demo]
    [--config PATH] [--version] [--help]
```

- `--gemini` — live mode, Gemini 3.8 Flash (or `--model`).
- `--message TEXT` — ask one question and exit.
- `--demo` — run one offline exchange and exit.
- `--file PATH` — summarise a text file (or answer `--message`
  about it). Offline mode gives a canned summary note; live mode
  sends the file text to Gemini (first 20,000 characters).
- `--quad` — 4 perspectives in offline mode; still ONE model call
  in live mode.
- `--version` — prints `garland-38-plus.py 1.0.0`.
- `--help` — prints all options.

Interactive chat commands: `/help`, `/clear`, `/quit`.

## Errors — clear, not crashes

| Situation | What the buyer sees |
|---|---|
| No key in live mode | "No Gemini API key supplied…" + where to get one |
| Bad key (401 / 403) | "Gemini rejected the API key…" |
| Bad request (400) | "Gemini rejected the request (HTTP 400)…" |
| No internet | "Could not reach Gemini…" |
| Timeout (default 60s) | "Gemini took too long to reply…" |
| `requests` not installed | "The 'requests' library is not installed…" |
| Missing / empty file | "Error: file not found / file is empty…" |
| Bad config values | Warning + safe default (temperature 0.7, history 20, timeout 60) |

## What the buyer must supply to go live

1. Their own Google account.
2. Their own Gemini API key from Google AI Studio — free to create,
   entered in their own terminal as `GEMINI_API_KEY`, never in chat
   and never in a public file.
3. Their own Gemini usage, billed by Google to their account.

Nothing else is needed. No other API, account, or key is used.
