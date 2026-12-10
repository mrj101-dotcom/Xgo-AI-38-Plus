#!/usr/bin/env python3
"""
Garland AI 3.8 Plus — Premium AI Assistant Starter
====================================================
A premium personal AI assistant template, built on Google
Gemini 3.8 Flash.

Modes:
  1. Offline demo mode (default) — canned replies, no key, no
     network. The banner says "offline demo mode" so nobody is
     misled. Run:  python3 garland-38-plus.py
     Replies are instant — there are no artificial delays.
  2. Live mode — Google Gemini 3.8 Flash (hosted), with YOUR
     key from Google AI Studio. Run:
       python3 garland-38-plus.py --gemini
       python3 garland-38-plus.py --gemini --model gemini-3.8-flash
       python3 garland-38-plus.py --gemini --model gemini-3-pro
     The key comes from the GEMINI_API_KEY environment variable,
     --api-key, or config.json. No key is included in this pack.

Extra features:
  --quad            Quad mode: in offline mode, one question gets
                    4 canned perspectives (plan, list, draft,
                    explain). In live mode it is still ONE model
                    call — see README.md. It does NOT make the
                    model 4x faster or 4x smarter.
  --file FILE       Summarise a text file (offline mode gives a
                    canned summary note with word/line counts;
                    live mode sends the file text to Gemini).
  --temperature N   Creativity, 0.0-2.0 (default 0.7). Lower =
                    more focused, higher = more varied.
  --history-limit N Conversation history kept, 2-100 (default 20).
  --timeout N       Request timeout in seconds (default 60).
  --message TEXT    Ask one question and exit (no chat loop).
  --demo            Run one offline exchange and exit.

What this is NOT:
  - It is NOT Google Gemini, and it does NOT claim to beat
    Gemini, or any frontier model, on capability, model size,
    or scale. It is a starter that talks to Gemini 3.8 Flash
    when the buyer supplies their own key. See GEMINI.md.
  - It does NOT include a Gemini API key, a Google account,
    or any Gemini usage. Live answers are billed by Google
    to the buyer's own account, at Google's prices.
  - It does NOT send files, ask for passwords, make purchases,
    move money, or access email / calendar / accounts.
  - Offline mode is canned replies only. Live mode needs YOUR
    GEMINI_API_KEY, and any costs are yours, with Google.

No API keys are stored in this file. Never put a real key in
source code — use an environment variable or a command-line flag.
"""

import argparse
import json
import os
import re
import sys

VERSION = "1.0.0"

try:
    import requests
except ImportError:  # Clear fallback if requests is not installed.
    requests = None

DEFAULT_GEMINI_MODEL = "gemini-3.8-flash"
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta"

# Canned replies — offline mode only, no network at all, instant.
DEMO_REPLIES = {
    "hello": (
        "Hello! I'm Garland AI 3.8 Plus, running in offline demo mode — "
        "no model is connected, so I'm using built-in replies. Try asking "
        "me to help plan your day, draft a short message, or make a list. "
        "Connect Gemini 3.8 Flash with your own key to switch on live answers."
    ),
    "plan": (
        "In offline demo mode I can: chat, help you plan, draft short "
        "messages, make simple lists, and explain things. Connect Gemini "
        "3.8 Flash (python3 garland-38-plus.py --gemini) with your own "
        "key to get live answers. Type /quit to stop, /clear to clear history."
    ),
    "list": (
        "Here is a list to get you started:\n"
        "  1. Pick one task and do it first\n"
        "  2. Reply to the most urgent message\n"
        "  3. Plan tomorrow in three short lines\n"
        "In live mode, ask for a list about your own topic and Gemini "
        "3.8 Flash will make one for you."
    ),
    "draft": (
        "Here is a draft you can copy and edit:\n"
        "  'Hi, thanks for getting in touch. I can help with that — "
        "here is what I suggest next, and when I can do it.'\n"
        "In live mode, tell Gemini who it is for and what you want "
        "to say, and it will draft the full message for you."
    ),
    "explain": (
        "In offline demo mode I can only give a short, built-in explanation. "
        "Here is the idea in plain words: break the topic into three "
        "parts — what it is, why it matters, and what to do next. "
        "In live mode, ask 'explain [your topic] simply' and Gemini "
        "3.8 Flash will explain it properly."
    ),
    "default": (
        "That's a good question. In offline demo mode I only have built-in "
        "replies, so I can't give a real answer to that one. Connect "
        "Gemini 3.8 Flash with your own key to get live answers: "
        "python3 garland-38-plus.py --gemini"
    ),
}


def load_config(path):
    """Load an optional JSON config file. Returns {} if absent."""
    if not path or not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            print("Warning: config file must contain a JSON object; ignoring it.")
            return {}
        return data
    except json.JSONDecodeError as e:
        print(f"Error: config file {path} is not valid JSON: {e}")
        sys.exit(1)
    except OSError as e:
        print(f"Error: could not read config file {path}: {e}")
        sys.exit(1)


def demo_reply(user_text, history):
    """Pick a canned reply for offline demo mode. Instant, no delays."""
    text = user_text.lower()
    if re.search(r"\b(hello|hi|hey|g'day|gday)\b", text):
        return DEMO_REPLIES["hello"]
    if "list" in text:
        return DEMO_REPLIES["list"]
    if "draft" in text:
        return DEMO_REPLIES["draft"]
    if any(w in text for w in ("explain", "what is", "what does", "how does")):
        return DEMO_REPLIES["explain"]
    if any(w in text for w in ("plan", "today", "schedule", "message", "help")):
        return DEMO_REPLIES["plan"]
    if "thank" in text:
        return "You're welcome — happy to help."
    return DEMO_REPLIES["default"]


def demo_file_summary(file_path, file_text, question):
    """Canned summary note for --file in offline mode (instant).

    This is NOT a real summary — it reports counts and a preview,
    and says plainly that a live model is needed for a real summary.
    """
    words = len(file_text.split())
    lines = file_text.count("\n") + (1 if file_text.strip() else 0)
    preview = file_text.strip()[:200].replace("\n", " ")
    return (
        f"Summary note for '{os.path.basename(file_path)}' — "
        f"this is NOT a real summary, because no model is connected.\n"
        f"  Lines: {lines} | Words: {words} | Characters: {len(file_text)}\n"
        f"  Starts with: {preview!r}\n"
        f"  Your question was: {question}\n"
        "In live mode (--gemini with your own key), Gemini 3.8 Flash "
        "will read this file and summarise it for real."
    )


def demo_quad_reply(user_text):
    """Quad mode in offline mode: 4 canned perspectives on one question.

    Returns one string with four labelled sections — plan, list,
    draft, explain — all from the canned replies. This is
    4 perspectives, not 4 models and not 4x capability.
    """
    sections = [
        ("1. PLAN", DEMO_REPLIES["plan"]),
        ("2. LIST", DEMO_REPLIES["list"]),
        ("3. DRAFT", DEMO_REPLIES["draft"]),
        ("4. EXPLAIN", DEMO_REPLIES["explain"]),
    ]
    out = [f"Quad — 4 perspectives on: {user_text!r}"]
    out.append("(Offline demo mode: built-in replies only. Live mode runs one model call.)")
    for label, reply in sections:
        out.append(f"\n{label}\n{reply}")
    return "\n".join(out)


def read_text_file(file_path, max_chars=20000):
    """Read a text file for --file. Returns (text, error)."""
    if not os.path.exists(file_path):
        return None, f"Error: file not found: {file_path}"
    if not os.path.isfile(file_path):
        return None, f"Error: not a file: {file_path}"
    try:
        with open(file_path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        return None, f"Error: could not read file {file_path}: {e}"
    if not text.strip():
        return None, f"Error: file is empty: {file_path}"
    if len(text) > max_chars:
        print(
            f"Note: file is {len(text)} characters; only the first "
            f"{max_chars} will be sent to the model.",
            file=sys.stderr,
        )
        text = text[:max_chars]
    return text, None


def gemini_reply(user_text, history, model, api_key, temperature=0.7, timeout=60):
    """Ask Google Gemini 3.8 Flash with the buyer's own key. Returns (reply, error)."""
    if requests is None:
        return None, (
            "The 'requests' library is not installed, so I can't reach "
            "Gemini. Install it with: pip install requests — then try again."
        )
    if not api_key:
        return None, (
            "No Gemini API key supplied. Set GEMINI_API_KEY or pass --api-key. "
            "Get your own key free from Google AI Studio — see GEMINI.md. "
            "Never put a real key in source code."
        )
    contents = []
    for m in history + [{"role": "user", "content": user_text}]:
        role = "model" if m.get("role") == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": m.get("content", "")}]})
    try:
        resp = requests.post(
            GEMINI_BASE_URL + "/models/%s:generateContent" % model,
            headers={
                "x-goog-api-key": api_key,
                "Content-Type": "application/json",
            },
            json={"contents": contents,
                  "generationConfig": {"temperature": temperature}},
            timeout=(10, timeout),
        )
    except requests.exceptions.ConnectionError:
        return None, "Could not reach Gemini. Check your internet connection."
    except requests.exceptions.Timeout:
        return None, (
            f"Gemini took too long to reply ({timeout}s). "
            "Try again, or raise the timeout with --timeout N."
        )
    except requests.RequestException as e:
        return None, f"Error talking to Gemini: {e}"
    if resp.status_code == 400:
        return None, f"Gemini rejected the request (HTTP 400): {resp.text[:200]}"
    if resp.status_code in (401, 403):
        return None, "Gemini rejected the API key (HTTP %s). Check your key." % resp.status_code
    if resp.status_code != 200:
        return None, f"Gemini returned HTTP {resp.status_code}: {resp.text[:200]}"
    try:
        data = resp.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip(), None
    except (ValueError, KeyError, IndexError):
        return None, "Gemini replied in a format I didn't understand."


def main():
    parser = argparse.ArgumentParser(
        description="Garland AI 3.8 Plus — premium assistant starter on Gemini 3.8 Flash (offline demo mode by default)."
    )
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    parser.add_argument("--config", default="config.json",
                        help="Optional JSON config file (default: config.json if present)")
    parser.add_argument("--gemini", action="store_true",
                        help="Live mode: talk to Google Gemini 3.8 Flash "
                             "with your own GEMINI_API_KEY from Google AI Studio. "
                             "Default model gemini-3.8-flash — see GEMINI.md.")
    parser.add_argument("--model", default=None,
                        help="Model name to use. Default: gemini-3.8-flash. "
                             "Pro option: gemini-3-pro.")
    parser.add_argument("--api-key", default=None,
                        help="Gemini API key (or set GEMINI_API_KEY). "
                             "Never put a real key in source code.")
    parser.add_argument("--temperature", type=float, default=None,
                        help="Creativity 0.0-2.0 (default 0.7). Lower = more "
                             "focused, higher = more varied.")
    parser.add_argument("--history-limit", type=int, default=None,
                        help="Conversation history kept, 2-100 messages "
                             "(default 20).")
    parser.add_argument("--timeout", type=float, default=None,
                        help="Request timeout in seconds (default 60). "
                             "Connection timeout is always 10s.")
    parser.add_argument("--file", default=None, metavar="PATH",
                        help="Read a text file and summarise it. Offline mode "
                             "gives a canned summary note (counts + preview); "
                             "live mode sends the file text to Gemini. "
                             "Use --message to ask a different question "
                             "about the file instead of summarising it.")
    parser.add_argument("--quad", action="store_true",
                        help="Quad mode: offline mode gives 4 canned perspectives "
                             "(plan, list, draft, explain) on one question. "
                             "Live mode is still one model call. "
                             "No 4x speed or 4x capability claim.")
    parser.add_argument("--demo", action="store_true",
                        help="Run one offline exchange (hello / plan today) and exit, no chat loop.")
    parser.add_argument("--message", default=None, metavar="TEXT",
                        help="Ask one question and exit (no interactive chat loop).")
    args = parser.parse_args()

    config = load_config(args.config)
    gemini_config = config.get("gemini") if isinstance(config.get("gemini"), dict) else {}
    model = args.model or gemini_config.get("model") or DEFAULT_GEMINI_MODEL
    gemini_api_key = (args.api_key or os.environ.get("GEMINI_API_KEY")
                      or gemini_config.get("api_key") or "")

    if args.history_limit is not None:
        history_limit = args.history_limit
    else:
        try:
            history_limit = int(config.get("history_limit", 20))
        except (TypeError, ValueError):
            print("Warning: bad history_limit in config; using 20.", file=sys.stderr)
            history_limit = 20
    if history_limit < 2:
        print("Warning: history_limit below 2; using 2.", file=sys.stderr)
        history_limit = 2
    if history_limit > 100:
        print("Warning: history_limit above 100; using 100 (the maximum).",
              file=sys.stderr)
        history_limit = 100
    if args.temperature is not None:
        temperature = args.temperature
    else:
        try:
            temperature = float(config.get("temperature", 0.7))
        except (TypeError, ValueError):
            print("Warning: bad temperature in config; using 0.7.", file=sys.stderr)
            temperature = 0.7
    if not 0.0 <= temperature <= 2.0:
        print("Warning: temperature must be 0.0-2.0; using 0.7.", file=sys.stderr)
        temperature = 0.7
    if args.timeout is not None:
        timeout = args.timeout
    else:
        try:
            timeout = float(config.get("timeout", 60))
        except (TypeError, ValueError):
            print("Warning: bad timeout in config; using 60.", file=sys.stderr)
            timeout = 60
    if timeout <= 0:
        print("Warning: timeout must be above 0; using 60.", file=sys.stderr)
        timeout = 60

    if args.gemini:
        mode = "gemini"
        print(f"Garland AI 3.8 Plus — LIVE mode, Google Gemini, model '{model}' (your own key)")
    else:
        mode = "demo"
        print("Garland AI 3.8 Plus — offline demo mode (no model connected)")
        print("Tip: run with --gemini for live Gemini 3.8 Flash answers")
        print("with your own key from Google AI Studio. See GEMINI.md.")
    print(f"Settings: temperature {temperature}, history limit {history_limit}, "
          f"timeout {timeout:g}s (offline demo mode is instant — no network).")
    print("Type /help for commands, /quit to stop.\n")

    history = []  # In-session only — nothing is saved to disk.

    if args.file:
        question = (args.message.strip() if args.message and args.message.strip()
                    else "Please summarise this file in a few bullet points.")
        file_text, error = read_text_file(args.file)
        if error:
            print(error)
            return 1
        print(f"File: {args.file}")
        print(f"You: {question}\n")
        if mode == "demo":
            print(f"Garland AI 3.8 Plus: {demo_file_summary(args.file, file_text, question)}\n")
            return 0
        prompt = f"{question}\n\n--- File contents ---\n{file_text}"
        reply, error = gemini_reply(prompt, history, model, gemini_api_key,
                                    temperature, timeout)
        if error:
            print(f"[Error] {error}\n")
            return 1
        print(f"Garland AI 3.8 Plus: {reply}\n")
        return 0

    if args.demo or args.message is not None:
        demo_texts = ["hello", "help me plan today"] if args.demo else [args.message]
        for text in demo_texts:
            if not text or not text.strip():
                print('Error: --message needs some text. Example: python3 garland-38-plus.py --message "hello"')
                return 1
            print(f"You: {text}")
            if mode == "demo" and args.quad:
                reply = demo_quad_reply(text)
                print(f"\nGarland AI 3.8 Plus: {reply}\n")
            elif mode == "demo":
                reply = demo_reply(text, history)
                print(f"\nGarland AI 3.8 Plus: {reply}\n")
            else:
                if args.quad:
                    print("Quad note: live mode is ONE model call, not 4. "
                          "For 4 live perspectives, run 4 separate calls — "
                          "that needs 4x the compute.")
                reply, error = gemini_reply(text, history, model, gemini_api_key,
                                            temperature, timeout)
                print(f"\n[Error] {error}\n" if error else f"\nGarland AI 3.8 Plus: {reply}\n")
                if error:
                    continue
            history.append({"role": "user", "content": text})
            history.append({"role": "assistant", "content": reply})
            history = history[-history_limit:]
        return 0

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if not user_text:
            continue
        if user_text == "/quit":
            print("Goodbye!")
            break
        if user_text == "/clear":
            history = []
            print("History cleared.")
            continue
        if user_text == "/help":
            print("Commands: /help, /clear, /quit")
            print("Offline demo mode: built-in replies only — try 'make a list', "
                  "'draft a message', or 'explain this simply'.")
            print("Live: --gemini (Google Gemini 3.8 Flash, your own key — see GEMINI.md).")
            print(f"Model: {model} | temperature {temperature} | "
                  f"history limit {history_limit} | timeout {timeout:g}s")
            continue

        if mode == "demo":
            reply = (demo_quad_reply(user_text) if args.quad
                     else demo_reply(user_text, history))
            print(f"\nGarland AI 3.8 Plus: {reply}\n")
        else:
            if args.quad:
                print("Quad note: live mode is ONE model call, not 4.")
            reply, error = gemini_reply(user_text, history, model, gemini_api_key,
                                        temperature, timeout)
            if error:
                print(f"\n[Error] {error}\n")
                continue
            print(f"\nGarland AI 3.8 Plus: {reply}\n")

        history.append({"role": "user", "content": user_text})
        history.append({"role": "assistant", "content": reply})
        history = history[-history_limit:]


if __name__ == "__main__":
    sys.exit(main())
