# Guess the Secret Number


from random import randint

def secret_number():
    number = randint(1, 100)
    Guess = 0

    while Guess != number:
        Guess = int(input("Guess the secret number(1, 100): "))

        if Guess < number:
            print("Too high")

        elif Guess > number:
            print("Too low")

        else:
            print("Congratulations! You have guessed the secret number")

secret_number()
