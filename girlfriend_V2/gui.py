import tkinter as tk
from .core import GirlfriendV2

class ChatWindow:
    def __init__(self, mode="friendly"):
        self.bot = GirlfriendV2(mode)
        self.root = tk.Tk()
        self.root.title("Girlfriend_V2 Chat")
        self.text = tk.Text(self.root, wrap="word", height=20, width=50)
        self.text.pack(padx=10, pady=10)
        self.entry = tk.Entry(self.root, width=40)
        self.entry.pack(side=tk.LEFT, padx=10)
        self.btn = tk.Button(self.root, text="Send", command=self.send)
        self.btn.pack(side=tk.RIGHT, padx=10)
        self.root.bind("<Return>", lambda e: self.send())

    def send(self):
        msg = self.entry.get().strip()
        if not msg:
            return
        self.text.insert(tk.END, f"You: {msg}\n")
        reply = self.bot.chat(msg)
        self.text.insert(tk.END, f"AI: {reply}\n\n")
        self.entry.delete(0, tk.END)

    def run(self):
        self.root.mainloop()
