# 🔐 Password Manager (Encrypted)

import json
from cryptography.fernet import Fernet
import os

# Key yaratish (1 marta ishlatiladi)
def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

# Keyni yuklash
def load_key():
    return open("key.key", "rb").read()

# Faylni encrypt qilish
def encrypt_file(key):
    f = Fernet(key)
    with open("passwords.json", "rb") as file:
        data = file.read()
    encrypted = f.encrypt(data)

    with open("passwords_encrypted.json", "wb") as file:
        file.write(encrypted)

# Faylni decrypt qilish
def decrypt_file(key):
    f = Fernet(key)
    with open("passwords_encrypted.json", "rb") as file:
        encrypted_data = file.read()
    decrypted = f.decrypt(encrypted_data)

    with open("passwords_decrypted.json", "wb") as file:
        file.write(decrypted)

# Oddiy password saqlash
def add_password(site, username, password):
    data = {}

    if os.path.exists("passwords.json"):
        with open("passwords.json", "r") as file:
            data = json.load(file)

    data[site] = {"username": username, "password": password}

    with open("passwords.json", "w") as file:
        json.dump(data, file, indent=4)

# MISOL
# generate_key()
# key = load_key()
# add_password("gmail.com", "user123", "mypassword")
# encrypt_file(key)