from cryptography.fernet import Fernet

# Use a fixed key during testing/development
key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt(message):
    return cipher.encrypt(message.encode())

def decrypt(token):
    return cipher.decrypt(token).decode()