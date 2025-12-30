import tkinter as tk
from tkinter import ttk
import re

def evaluate_password(event=None):
    password = entry.get()
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 2
    else:
        feedback.append("• At least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("• Add uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("• Add lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("• Add number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("• Add special character")

    if score <= 2:
        strength = "Very Weak"
        color = "red"
        bar_style = "red.Horizontal.TProgressbar"
    elif score <= 4:
        strength = "Weak"
        color = "orange"
        bar_style = "orange.Horizontal.TProgressbar"
    elif score <= 6:
        strength = "Medium"
        color = "blue"
        bar_style = "blue.Horizontal.TProgressbar"
    else:
        strength = "Strong"
        color = "green"
        bar_style = "green.Horizontal.TProgressbar"

    result_label.config(text=f"Strength: {strength} ({score}/7)", fg=color)
    progress['value'] = score
    progress.configure(style=bar_style)

    if password == "":
        feedback_text.set("")
        result_label.config(text="Strength:")
        progress['value'] = 0
    elif feedback:
        feedback_text.set("\n".join(feedback))
    else:
        feedback_text.set("✔ Strong password!")

def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        toggle_btn.config(text="Hide")
    else:
        entry.config(show="*")
        toggle_btn.config(text="Show")

root = tk.Tk()
root.title("Real-Time Password Strength Checker")
root.geometry("460x430")
root.resizable(False, False)

style = ttk.Style(root)
style.theme_use('default')

style.configure("red.Horizontal.TProgressbar", background="red")
style.configure("orange.Horizontal.TProgressbar", background="orange")
style.configure("blue.Horizontal.TProgressbar", background="blue")
style.configure("green.Horizontal.TProgressbar", background="green")

tk.Label(root, text="🔐 Password Strength Checker",
         font=("Arial", 20, "bold")).pack(pady=10)

tk.Label(root, text="Type Password:",
         font=("Arial", 18)).pack(pady=5)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 18))
entry.pack()
entry.bind("<KeyRelease>", evaluate_password)

toggle_btn = tk.Button(root, text="Show", command=toggle_password)
toggle_btn.pack(pady=10)

progress = ttk.Progressbar(root, length=320, maximum=7)
progress.pack(pady=10)

result_label = tk.Label(root, text="Strength :",
                        font=("Arial", 16, "bold"))
result_label.pack(pady=5)

feedback_text = tk.StringVar()
tk.Label(root, textvariable=feedback_text,
         font=("Arial", 10),
         justify="left",
         fg="gray").pack(pady=10)

root.mainloop()
