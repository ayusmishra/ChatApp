import bcrypt
import os
import json

USER_DB = 'users.db'

def load_users():
    if not os.path.exists(USER_DB):
        return {}
    with open(USER_DB, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_users(users):
    with open(USER_DB, 'w', encoding='utf-8') as f:
        json.dump(users, f)

def register_user(username, password):
    users = load_users()
    if username in users:
        return False, "Username already exists."
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    users[username] = hashed_pw
    save_users(users)
    return True, "Registration successful."

def login_user(username, password):
    users = load_users()
    if username not in users:
        return False, "Username not found."
    stored_password = users[username]
    if bcrypt.checkpw(password.encode(), stored_password.encode()):
        return True, "Login successful."
    return False, "Incorrect password."