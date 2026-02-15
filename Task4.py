# =========================
# Task 4 - File Encryption Tool (AES based)
# =========================

from cryptography.fernet import Fernet
import os


# 1) Generate encryption key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("[+] Key generated and saved as secret.key")


# 2) Load key
def load_key():
    return open("secret.key", "rb").read()


# 3) Encrypt file
def encrypt_file(file_path):
    if not os.path.exists(file_path):
        print("[-] File not found!")
        return

    key = load_key()
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    with open(file_path, "wb") as file:
        file.write(encrypted_data)

    print("[+] File encrypted successfully!")


# 4) Decrypt file
def decrypt_file(file_path):
    if not os.path.exists(file_path):
        print("[-] File not found!")
        return

    key = load_key()
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    try:
        decrypted_data = fernet.decrypt(data)
    except:
        print("[-] Invalid key or file not encrypted!")
        return

    with open(file_path, "wb") as file:
        file.write(decrypted_data)

    print("[+] File decrypted successfully!")


# 5) Menu
def main():
    print("=== File Encryption Tool ===")

    print("\n1. Generate Key")
    print("2. Encrypt File")
    print("3. Decrypt File")

    choice = input("Enter choice: ")

    if choice == "1":
        generate_key()

    elif choice == "2":
        file_path = input("Enter file path: ")
        encrypt_file(file_path)

    elif choice == "3":
        file_path = input("Enter file path: ")
        decrypt_file(file_path)

    else:
        print("Invalid choice")


# Run program
if __name__ == "__main__":
    main()

