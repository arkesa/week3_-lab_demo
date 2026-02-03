# app.py
# Simple user registration/login system (insecure by default)
import hashlib
import re
import hashlib

users = {}

def register():
    print("=== Register ===")

    while True:
        username = input("Enter username: ").strip()

        if re.fullmatch(r'[a-zA-Z0-9]{3,20}', username):
            break
        else:
            print("Invalid username (3–20 letters or numbers only)")
        

    password = input("Enter password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    users[username] = hashed_password
    print("User registered successfully!")
   

    # Vulnerable: storing plaintext password    

def login():
    print("=== Login ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Vulnerable: plain comparison, no hashing
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if username in users and users[username] == hashed_password:
        print("Login successful!")
    else:
        print("Login failed!")

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose option: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option")

            

if __name__ == "__main__":
    try:        
        # vulnerable code
     main()

    except Exception:

        print("An error occurred. Please try again.")
    
