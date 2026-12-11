# Indefinite Loop in Python : We don't know how many times the loop will run. It will run until a certain condition is met.
num = int(input("Enter a positive number: "))
while num >= 0:
    print(f"User input is {num}.")
    num = int(input("Enter a positive number: "))
print("User input is negative. Exiting the loop.")