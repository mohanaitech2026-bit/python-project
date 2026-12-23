import random

secret_number = random.randint(1, 10)
print("Welcome to Number Guessing Game!")

while True:
    guess = int(input("Guess a number between 1 and 10: "))
    
    if guess == secret_number:
        print("Congratulations! You won!")
        break
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")
