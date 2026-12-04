age=int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

num=int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
username=input("Enter your username: ")
email=input("Enter your email: ")
if username == "" or "@gmail.com" not in email:
    print("Invalid username or email.")
else:
    print("Valid username and email.")
