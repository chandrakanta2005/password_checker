import tkinter as tk
from tkinter import ttk
import re

def check_strength(password):
    score = 0

    # Length
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1

    # Numbers
    if re.search(r"\d", password):
        score += 1

    # Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    return score


def update_strength(*args):
    password = password_var.get()
    score = check_strength(password)

    progress['value'] = score

    if score <= 2:
        strength_label.config(text="Weak ❌", fg="red")
    elif score <= 4:
        strength_label.config(text="Moderate ⚠️", fg="orange")
    elif score == 5:
        strength_label.config(text="Strong ✅", fg="blue")
    else:
        strength_label.config(text="Very Strong 🔥", fg="green")


def toggle_password():
    if show_password_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


# Main Window
root = tk.Tk()
root.title("Password Complexity Checker")
root.geometry("400x300")
root.resizable(False, False)

# Style
style = ttk.Style()
style.theme_use("clam")

# Variables
password_var = tk.StringVar()
password_var.trace("w", update_strength)
show_password_var = tk.BooleanVar()

# Title
title_label = tk.Label(root, text="🔐 Password Complexity Checker", 
                       font=("Arial", 14, "bold"))
title_label.pack(pady=15)

# Password Entry
password_entry = tk.Entry(root, textvariable=password_var, 
                          show="*", font=("Arial", 12), width=25)
password_entry.pack(pady=10)

# Show Password Checkbox
show_check = tk.Checkbutton(root, text="Show Password",
                            variable=show_password_var,
                            command=toggle_password)
show_check.pack()

# Progress Bar
progress = ttk.Progressbar(root, length=250, maximum=6)
progress.pack(pady=15)

# Strength Label
strength_label = tk.Label(root, text="Enter a password",
                          font=("Arial", 12, "bold"))
strength_label.pack()

# Run App
root.mainloop()