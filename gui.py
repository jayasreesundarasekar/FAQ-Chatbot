"""
CodeAlpha_FAQChatbot - Simple Chat UI (Tkinter)
------------------------------------------------
A lightweight desktop chat window for interacting with the FAQChatbot.
Tkinter ships with standard Python on Windows, so no extra install is needed for the UI itself.
"""

import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

from chatbot import FAQChatbot


class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeAlpha - FAQ Chatbot")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f2f5")
        self.root.resizable(True, True)

        self.bot = FAQChatbot()

        # --- Header ---
        header = tk.Label(
            root, text="💬 FAQ Chatbot", font=("Segoe UI", 16, "bold"),
            bg="#4a6fa5", fg="white", pady=12
        )
        header.pack(fill=tk.X)

        # --- Chat display area ---
        self.chat_area = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, state="disabled", font=("Segoe UI", 10),
            bg="white", fg="#222222", padx=10, pady=10
        )
        self.chat_area.pack(padx=10, pady=(10, 5), fill=tk.BOTH, expand=True)
        self.chat_area.tag_config("bot", foreground="#1a5276")
        self.chat_area.tag_config("user", foreground="#145a32")
        self.chat_area.tag_config("time", foreground="#888888", font=("Segoe UI", 8))

        # --- Input area ---
        input_frame = tk.Frame(root, bg="#f0f2f5")
        input_frame.pack(padx=10, pady=(0, 10), fill=tk.X)

        self.entry = tk.Entry(input_frame, font=("Segoe UI", 11))
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6, padx=(0, 8))
        self.entry.bind("<Return>", lambda event: self.send_message())
        self.entry.focus()

        send_btn = tk.Button(
            input_frame, text="Send", command=self.send_message,
            bg="#4a6fa5", fg="white", font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT, padx=16, cursor="hand2"
        )
        send_btn.pack(side=tk.RIGHT)

        self._display_message(
            "bot",
            "Hi! I'm your FAQ assistant. Ask me a question about the CodeAlpha internship.",
        )

    def _display_message(self, sender, text):
        self.chat_area.configure(state="normal")
        timestamp = datetime.now().strftime("%H:%M")
        label = "Bot" if sender == "bot" else "You"
        tag = "bot" if sender == "bot" else "user"
        self.chat_area.insert(tk.END, f"{label}: ", tag)
        self.chat_area.insert(tk.END, f"{text}\n", None)
        self.chat_area.insert(tk.END, f"    {timestamp}\n\n", "time")
        self.chat_area.configure(state="disabled")
        self.chat_area.see(tk.END)

    def send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return
        self._display_message("user", user_text)
        self.entry.delete(0, tk.END)

        answer, matched_question, score = self.bot.get_response(user_text)
        self._display_message("bot", answer)


def main():
    root = tk.Tk()
    ChatApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
