import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime


class RuleBasedChatbot:

    def __init__(self):

        self.responses = {
            "hello": "Hello! How can I help you today?",
            "hi": "Hi! Welcome.",
            "how are you": "I'm doing great! Thanks for asking.",
            "your name": "I'm a Rule-Based Chatbot developed using Python.",
            "what can you do": "I can answer simple predefined questions.",
            "help": "Try asking me about my name, greeting me, or asking how I am.",
            "thank you": "You're welcome!",
            "thanks": "Happy to help!",
            "bye": "Goodbye! Have a great day!"
        }

    def get_response(self, message):

        message = message.lower()

        for key in self.responses:
            if key in message:
                return self.responses[key]

        return "Sorry, I don't understand that."


bot = RuleBasedChatbot()


def send_message(event=None):

    user_message = user_entry.get().strip()

    if user_message == "":
        return

    time = datetime.now().strftime("%H:%M")

    chat_window.config(state=tk.NORMAL)

    chat_window.insert(
        tk.END,
        f"You ({time}): {user_message}\n"
    )

    response = bot.get_response(user_message)

    chat_window.insert(
        tk.END,
        f"Bot ({time}): {response}\n\n"
    )

    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)

    user_entry.delete(0, tk.END)


def clear_chat():
    chat_window.config(state=tk.NORMAL)
    chat_window.delete(1.0, tk.END)
    chat_window.config(state=tk.DISABLED)


root = tk.Tk()
root.title("Rule-Based Chatbot")
root.geometry("650x550")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🤖 Rule-Based Chatbot",
    font=("Arial", 18, "bold"),
    fg="blue"
)
title.pack(pady=10)

chat_window = scrolledtext.ScrolledText(
    root,
    width=75,
    height=22,
    font=("Arial", 11),
    state=tk.DISABLED
)

chat_window.pack(padx=10)

user_entry = tk.Entry(
    root,
    width=50,
    font=("Arial", 12)
)

user_entry.pack(side=tk.LEFT, padx=10, pady=15)

user_entry.bind("<Return>", send_message)

send_button = tk.Button(
    root,
    text="Send",
    command=send_message,
    bg="green",
    fg="white",
    width=10
)

send_button.pack(side=tk.LEFT)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_chat,
    bg="blue",
    fg="white",
    width=10
)

clear_button.pack(side=tk.LEFT, padx=5)

exit_button = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="red",
    fg="white",
    width=10
)

exit_button.pack(side=tk.LEFT)

root.mainloop()