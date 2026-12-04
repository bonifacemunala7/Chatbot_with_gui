"""Tkinter GUI for the chat bot. Keep this file next to chat_v2.py.

Run: python chat_gui.py
"""
import threading
import tkinter as tk
from datetime import datetime
from tkinter import scrolledtext

from chat_v2 import make_ai_reply, rule_reply


class ChatApp:
    def __init__(self, root):
        self.root = root
        self.ai = make_ai_reply()
        self.reply = self.ai or rule_reply
        self.state = {}

        mode = "AI mode" if self.ai else "rule-based mode"
        root.title(f"Chat Bot ({mode})")
        root.geometry("460x560")
        root.minsize(320, 360)

        # Chat history
        self.box = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, state="disabled", font=("Helvetica", 12),
            padx=10, pady=10, relief="flat",
        )
        self.box.pack(fill=tk.BOTH, expand=True, padx=8, pady=(8, 4))
        self.box.tag_config("you", foreground="#1a5fb4", font=("Helvetica", 12, "bold"))
        self.box.tag_config("bot", foreground="#26a269", font=("Helvetica", 12, "bold"))
        self.box.tag_config("sys", foreground="#888888", font=("Helvetica", 10, "italic"))

        # Input row
        row = tk.Frame(root)
        row.pack(fill=tk.X, padx=8, pady=(0, 8))
        self.entry = tk.Entry(row, font=("Helvetica", 12))
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6)
        self.entry.bind("<Return>", lambda e: self.send())
        self.entry.focus()
        tk.Button(row, text="Send", command=self.send, padx=14).pack(side=tk.LEFT, padx=(6, 0))
        tk.Button(row, text="Clear", command=self.clear, padx=10).pack(side=tk.LEFT, padx=(6, 0))

        self.add("sys", f"Running in {mode}. Type 'help' for ideas, 'exit' to quit.\n")

    def add(self, tag, text, label=None):
        self.box.config(state="normal")
        if label:
            self.box.insert(tk.END, label + " ", tag)
        self.box.insert(tk.END, text + "\n\n" if label else text + "\n")
        self.box.config(state="disabled")
        self.box.see(tk.END)

    def clear(self):
        self.box.config(state="normal")
        self.box.delete("1.0", tk.END)
        self.box.config(state="disabled")

    def send(self):
        message = self.entry.get().strip()
        if not message:
            return
        self.entry.delete(0, tk.END)
        if message.lower() == "exit":
            self.root.destroy()
            return
        self.add("you", message, "You:")
        self.entry.config(state="disabled")
        # Run in a thread so slow API calls don't freeze the window
        threading.Thread(target=self.worker, args=(message,), daemon=True).start()

    def worker(self, message):
        try:
            answer = self.reply(message, self.state)
        except Exception as e:
            answer = f"(AI error: {e}) " + rule_reply(message, self.state)
        self.root.after(0, self.show_answer, message, answer)

    def show_answer(self, message, answer):
        self.add("bot", answer, "Bot:")
        self.entry.config(state="normal")
        self.entry.focus()
        stamp = datetime.now().isoformat(timespec="seconds")
        with open("chat_log.txt", "a", encoding="utf-8") as log:
            log.write(f"[{stamp}] You: {message}\n[{stamp}] Bot: {answer}\n")


if __name__ == "__main__":
    root = tk.Tk()
    ChatApp(root)
    root.mainloop()
