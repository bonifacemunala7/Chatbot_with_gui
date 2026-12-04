"""Chat bot: rule-based with memory, plus optional Claude API mode.

Run:      python chat_v2.py
AI mode:  pip install anthropic
          export ANTHROPIC_API_KEY=your_key
          python chat_v2.py          (auto-detected)
"""
import os
import random
import re
from datetime import datetime

# ---------- Rule-based mode ----------

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are 10 kinds of people: those who know binary and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: can I join you?",
]

def rule_reply(message, state):
    text = message.lower()

    # Memory: learn the user's name
    m = re.search(r"\bmy name is (\w+)", text)
    if m:
        state["name"] = m.group(1).capitalize()
        return f"Nice to meet you, {state['name']}!"
    if re.search(r"\bwhat('s| is) my name\b", text):
        return f"Your name is {state['name']}." if "name" in state else "You haven't told me yet."

    rules = [
        (r"\bhelp\b", lambda: "Try: hi, how are you, my name is X, time, date, joke, exit."),
        (r"\b(time)\b", lambda: datetime.now().strftime("It's %H:%M.")),
        (r"\b(date|today)\b", lambda: datetime.now().strftime("Today is %A, %B %d, %Y.")),
        (r"\bjoke\b", lambda: random.choice(JOKES)),
        (r"\bhow are you\b", lambda: random.choice(["I'm fine, thank you!", "Doing great, you?"])),
        (r"\b(hello|hi|hey)\b", lambda: f"Hello{', ' + state['name'] if 'name' in state else ''}! How are you?"),
        (r"\b(thanks|thank you)\b", lambda: "You're welcome!"),
        (r"\b(bye|goodbye)\b", lambda: "Goodbye! Type 'exit' to quit."),
        (r"\byour name\b", lambda: "I'm Python Chat Bot."),
    ]
    for pattern, answer in rules:
        if re.search(pattern, text):
            return answer()
    return "Sorry, I don't understand that yet. Type 'help' for ideas."

# ---------- AI mode ----------

def make_ai_reply():
    """Return a reply function backed by Claude, or None if unavailable."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    try:
        import anthropic
    except ImportError:
        return None

    client = anthropic.Anthropic()
    history = []

    def ai_reply(message, state):
        history.append({"role": "user", "content": message})
        resp = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=500,
            system="You are a friendly, concise chat bot. Keep replies short.",
            messages=history,
        )
        text = resp.content[0].text
        history.append({"role": "assistant", "content": text})
        return text

    return ai_reply

# ---------- Main loop ----------

def main():
    ai = make_ai_reply()
    reply = ai or rule_reply
    state = {}

    print("Simple Chat Program", "(AI mode)" if ai else "(rule-based mode)")
    print("Type 'exit' to quit.\n")

    with open("chat_log.txt", "a", encoding="utf-8") as log:
        while True:
            try:
                message = input("You: ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nChat ended.")
                break
            if not message:
                continue
            if message.lower() == "exit":
                print("Chat ended.")
                break

            try:
                answer = reply(message, state)
            except Exception as e:  # network/API errors shouldn't crash the chat
                answer = f"(AI error: {e}) " + rule_reply(message, state)

            print("Bot:", answer)
            stamp = datetime.now().isoformat(timespec="seconds")
            log.write(f"[{stamp}] You: {message}\n[{stamp}] Bot: {answer}\n")
            log.flush()

if __name__ == "__main__":
    main()
