
import json
import getpass
from datetime import datetime
import os

USERS_FILE = 'users.json'
AUDIT_LOG = 'audit.log'

def load_users():
    if not os.path.exists("users.json"):
        return {}
    with open("users.json", "r") as file:
        return json.load(file)


def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def log_action(username, action):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(AUDIT_LOG, 'a') as f:
        f.write(f'[{timestamp}] {username}: {action}\n')

def authenticate():
    users = load_users()
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    user = users.get(username)
    if user and user['password'] == password:
        print(f"\nWelcome, {username}!")
        log_action(username, "Logged in")
        return username, user['role']
    else:
        print("Invalid username or password.")
        return None, None

def add_user():
    users = load_users()
    username = input("Enter new username: ")
    if username in users:
        print("User already exists.")
        return
    password = getpass.getpass("Enter password: ")
    users[username] = {"password": password, "role": "Employee"}
    save_users(users)
    print(f"User {username} added.")
    log_action("admin", f"Added user {username}")

def assign_role():
    users = load_users()
    username = input("Enter username to assign role: ")
    if username not in users:
        print("User does not exist.")
        return
    role = input("Enter role (Admin/Manager/Employee): ")
    if role not in ["admin", "manager", "employee"]:
        print("Invalid role.")
        return
    users[username]['role'] = role
    save_users(users)
    print(f"Role '{role}' assigned to {username}.")
    log_action("admin", f"Assigned role '{role}' to {username}")

def view_users(current_user):
    users = load_users()
    print("\n--- All Users ---")
    for username, data in users.items():
        print(f"{username} - {data['role']}")
    log_action(current_user, "Viewed all users")

def employee_dashboard(username):
    while True:
        print("\n--- Employee Menu ---")
        print("1. View My Profile")
        print("0. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            users = load_users()
            print(f"Username: {username}")
            print(f"Role: {users[username]['role']}")
            log_action(username, "Viewed profile")
        elif choice == "0":
            log_action(username, "Logged out")
            break
        else:
            print("Invalid choice.")

def manager_dashboard(username):
    while True:
        print("\n--- Manager Menu ---")
        print("1. View Users")
        print("0. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            view_users(username)
        elif choice == "0":
            log_action(username, "Logged out")
            break
        else:
            print("Invalid choice.")

def main():
    username, role = authenticate()
    if not username:
        return

    if role == "Admin":
        while True:
            print("\n--- Admin Menu ---")
            print("1. Add user")
            print("2. Assign role")
            print("3. View all users")
            print("0. Logout")
            choice = input("Enter your choice: ")

            if choice == "1":
                add_user()
            elif choice == "2":
                assign_role()
            elif choice == "3":
                view_users(username)
            elif choice == "0":
                log_action(username, "Logged out")
                break
            else:
                print("Invalid choice.")

    elif role == "manager":
        manager_dashboard(username)

    elif role == "employee":
        employee_dashboard(username)

    

if __name__ == "__main__":
    main()
