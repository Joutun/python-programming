CORRECT_USERNAME = "admin"
CORRECT_PASSWORD = "secret123"

command = input("Do you want to quit the program (y/yes)? ").strip().lower()

if command == "y" or command == "yes":
    print("Thank you for using the program.")
else:
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if not username or not password:
        print("Error: Username and password cannot be empty.")
    elif username == CORRECT_USERNAME and password == CORRECT_PASSWORD:
        print(f"Welcome, {username}! User authenticated.")
    else:
        print(f"Authentication failed. The username '{username}' ({len(username)} characters) or password was incorrect.")
