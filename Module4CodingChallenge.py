# Author: Ridwan
# Date: June 29, 2025

import random

print("Welcome to the Magical Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("But beware, the number could change if you take too long!")

# Generate a random secret number between 1 and 100
secret_number = random.randint(1, 100)

# Main game loop
while True:
    for guess_count in range(1, 6):  # Player has 5 guesses
        guess = int(input("Enter your guess (" + str(guess_count) + "/5): "))

        if guess == secret_number:
            print("Congratulations! You guessed the number correctly!")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

    # Ask if the player wants to play again
    play_again = input("Do you want to keep playing? (yes or no): ").lower()

    if play_again == "yes":
        secret_number = random.randint(1, 100)  # Generate a new secret number
        print("\nOkay, I've picked a new number. Let's continue!")
    else:
        print("\nThe secret number was", secret_number)
        print("Thanks for playing!")
        break
