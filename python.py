import random
import string

password={}

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            password[website] = pwd
except:
    pass

def generate_password():
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password="".join(random.choice(characters) for _ in range(8))
    return password

def save_password(website, pwd):
    password[website] = pwd
    with open("passwords.txt", "a") as file:
        for site, pwd in password.items():
            file.write(f"{site}:{pwd}\n")
    print("Password saved successfully!")

def view_password(website):
    if website in password:
        print(f"Password for {website}: {password[website]}")
    else:
        print("No password found for this website.")

def view_all_passwords():
    if not password:
        print("No passwords saved.")
    else:
        print("Saved Passwords:")
        for site,pwd in password.items():
            print(f"{site}: {pwd}")

while True:
    print("\nPassword Manager")
    print("1. Generate Password")
    print("2. Save Password")
    print("3. View Password")
    print("4. View All Passwords")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        pwd = generate_password()
        print(f"Generated Password: {pwd}")
    elif choice == "2":
        website = input("Enter website name: ")
        pwd = input("Enter password: ")
        save_password(website, pwd)
    elif choice == "3":
        website = input("Enter website name: ")
        view_password(website)
    elif choice == "4":
        view_all_passwords()
    elif choice == "5":
        break
    else:
        print("Invalid choice. Please try again.")

