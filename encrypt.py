from cryptography.fernet import Fernet

def generate_key():
    return Fernet.generate_key()

def get_cipher(key):
    return Fernet(key)

def encrypt_data(data, key):
    cipher = get_cipher(key)
    return cipher.encrypt(data.encode()).decode()

def decrypt_data(data, key):
    cipher = get_cipher(key)
    return cipher.decrypt(data.encode()).decode()