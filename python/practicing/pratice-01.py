import getpass
import string

username = input("Enter username: ")

for attempt in range(1, 6):
    password = getpass.getpass(
        "Enter password (must include a special character): "
    )

    has_special_character = False

    for character in password:
        if character in string.punctuation:
            has_special_character = True
            break

    if has_special_character:
        break

    print(
        f"Your password must include at least one special character. "
        f"{5 - attempt} attempts left."
    )

if has_special_character:
    if username in password:
        print(
            "Your password is not secure. It should not contain your username.\n"
            "Please choose a different password."
        )
    else:
        print("Your password is secure. It does not contain your username.")
else:
    print("You have used all 5 attempts. Password was not accepted.")