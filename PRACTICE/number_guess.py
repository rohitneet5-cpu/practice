# number guessing game (for at least 3 attempts)

import random

secret = random.randint(1, 20)
attempts  = 0 

while attempts < 20:

    guess = int(input("Guess a number (1-20): "))

    attempts = attempts + 1 

    if guess == secret:
        print("congratulations")
        break
    else:
        print("try again")
