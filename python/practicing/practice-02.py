import string

username = input("Enter username: ")

for attempt in range(1, 6):
    if username == "admin":
        password = input("Enter password: ")
        if string.punctuation and any(char in string.punctuation for char in password):
            print("Admin login successful.")
            break
        else:
            remaining_attempts = 5 - attempt
            print(f"Invalid password. {remaining_attempts} attempts left.")
else:
    print("You have used all 5 attempts. Login failed.")