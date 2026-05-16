import socket
import threading
import tkinter as tk
from tkinter import simpledialog, messagebox
from datetime import datetime
import os

import auth

HOST = '127.0.0.1'
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Login/Register Dialog
root = tk.Tk()
root.withdraw()

def prompt_login():
    while True:
        action = simpledialog.askstring("Login/Register", "Type 'login' or 'register':")
        if action not in ('login', 'register'):
            messagebox.showerror("Error", "Please type 'login' or 'register'")
            continue

        username = simpledialog.askstring("Username", "Enter username:")
        password = simpledialog.askstring("Password", "Enter password:", show='*')
        if not username or not password:
            messagebox.showerror("Error", "Username and password are required.")
            continue

        if action == 'register':
            success, msg = auth.register_user(username, password)
        else:
            success, msg = auth.login_user(username, password)

        if success:
            return username
        else:
            messagebox.showerror("Error", msg)

username = prompt_login()
CHAT_LOG_DIR = "chat_logs"
os.makedirs(CHAT_LOG_DIR, exist_ok=True)
CHAT_LOG_PATH = os.path.join(CHAT_LOG_DIR, f"{username}.txt")

# GUI Setup
win = tk.Tk()
win.title(f"Chat - {username}")

chat_display = tk.Text(win, height=20, width=60, state='disabled')
chat_display.pack()

input_field = tk.Entry(win, width=50)
input_field.pack(side=tk.LEFT)

def load_history():
    if os.path.exists(CHAT_LOG_PATH):
        with open(CHAT_LOG_PATH, 'r') as f:
            chat_display.config(state='normal')
            chat_display.insert(tk.END, f.read())
            chat_display.config(state='disabled')

def send_message():
    msg = input_field.get()
    if msg:
        timestamp = datetime.now().strftime('%H:%M')
        full_msg = f"{username} [{timestamp}]: {msg}"
        client.send(full_msg.encode())
        input_field.delete(0, tk.END)
        save_message(full_msg + '\n')

def save_message(msg):
    with open(CHAT_LOG_PATH, 'a') as f:
        f.write(msg)

def receive():
    while True:
        try:
            msg = client.recv(65536).decode()

            chat_display.config(state='normal')
            if msg.startswith(username):
                chat_display.insert(tk.END, msg + '\n', 'self')
            else:
                chat_display.insert(tk.END, msg + '\n', 'other')
            chat_display.config(state='disabled')
            save_message(msg + '\n')
        except Exception as e:
            print(f"Receive Error: {e}")
            break

# Send button
btn_send = tk.Button(win, text="Send", command=send_message)
btn_send.pack(side=tk.LEFT)

# Text tag styles
chat_display.tag_config('self', foreground='green')
chat_display.tag_config('other', foreground='blue')

# Load history on start
load_history()

# Start receiving thread
threading.Thread(target=receive, daemon=True).start()

win.mainloop()