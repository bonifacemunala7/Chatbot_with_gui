# Python Chat Bot

A simple chat bot in Python with two interfaces (command line and desktop GUI) and two brains (built-in rules or Claude).

## Features

- **Rule-based mode** (no setup): greetings, time, date, jokes, help, and it remembers your name
- **AI mode** (optional): uses the Claude API with full conversation history, and falls back to the rules if a call fails
- **Command-line chat** (`chat_v2.py`) and **desktop GUI** (`chat_gui.py`, built with tkinter)
- Conversations are logged to `chat_log.txt`

## Files

| File | What it is |
|------|-----------|
| `chat_v2.py` | Chat logic and command-line chat |
| `chat_gui.py` | Tkinter window (needs `chat_v2.py` in the same folder) |

## Run it

```bash
python chat_v2.py     # command line
python chat_gui.py    # desktop GUI
```

Type `help` in the chat for ideas, and `exit` to quit.

## Enable AI mode

```bash
pip install anthropic
export ANTHROPIC_API_KEY=your_key_here
python chat_v2.py
```

The bot detects the key automatically. Without it, it runs in rule-based mode. Never commit your API key.

## Android (Termux)

1. Install [Termux](https://f-droid.org/packages/com.termux/) from F-Droid.
2. Run:
   ```bash
   pkg install python git
   git clone https://github.com/YOUR_USERNAME/python-chat-bot.git
   cd python-chat-bot
   python chat_v2.py
   ```
3. For AI mode: `pip install anthropic` and `export ANTHROPIC_API_KEY=...`

The command-line version works well on Android. The GUI (`chat_gui.py`) needs tkinter and a desktop display, so use it on Windows, macOS, or Linux.

## Ideas for next steps

- Streaming replies in AI mode
- A custom personality through the system prompt
- A web version that runs on any phone browser
