import tkinter as tk
import random
from datetime import datetime

# Bot logic function
def get_response(user_input):
    text = user_input.lower()

    if "hi" in text or "hello" in text:
        return random.choice(["Hello!", "Hi there!", "Hey!"])

    elif "how are you" in text:
        return "I'm doing great!"

    elif "your name" in text:
        return "I'm your AI assistant 🤖"

    elif "time" in text:
        return datetime.now().strftime("Current time: %H:%M:%S")

    elif "date" in text:
        return datetime.now().strftime("Today is: %A, %d %B %Y")

    elif "joke" in text:
        jokes = [
            "Why don’t programmers like nature? Too many bugs 😂",
            "Why did the computer get cold? It forgot to close Windows 🪟"
        ]
        return random.choice(jokes)

    elif "+" in user_input or "-" in user_input or "*" in user_input or "/" in user_input:
        try:
            return "Answer: " + str(eval(user_input))
        except:
            return "Invalid math expression"

    elif "bye" in text:
        return "Goodbye! 👋"

    else:
        return "I don't understand that."

# Send button function
def send_message():
    user_input = entry.get()
    if user_input.strip() == "":
        return

    chat_box.insert(tk.END, "You: " + user_input + "\n")
    response = get_response(user_input)
    chat_box.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)

# Create window
root = tk.Tk()
root.title("Rule based Chatbot")
root.geometry("400x500")

# Chat display
chat_box = tk.Text(root, height=20, width=45)
chat_box.pack(pady=10)

# Input field
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

# Send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack()

entry.bind("<Return>", lambda event: send_message())

# Run app
root.mainloop()
