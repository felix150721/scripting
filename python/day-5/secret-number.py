import random

secret_number = random.randint(1, 100) #start - 1 and end - 100
attempt = 0

while attempt < 10:
    guess = int(input("Guess the secret number between 1 and 100: "))
    attempt += 1
    
    if guess == secret_number:
        print("You Win!")
        break
    elif attempt == 10:
        print("Game Over")
        break
    elif guess > secret_number:
        print("Too high! Try again.")
    elif guess < secret_number:
        print("Too low! Try again.")
else:
    print("Game Over")

