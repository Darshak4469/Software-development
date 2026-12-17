# Week 5 - Practice 3: Number Guessing Game

import random

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 100.")

# Generate a random number between 1 and 100.
randomNumber = random.randint(1, 100)

# Count the number of valid guesses.
attempts = 0

while True:

    try:
        guess = int(input("\nEnter your guess: "))

        # Validate the allowed number range.
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        # Check whether the guess is correct.
        if guess == randomNumber:
            print("\nCongratulations! You guessed correctly!")
            print(f"The correct number was {randomNumber}.")
            print(f"Total attempts: {attempts}")
            break

        elif guess < randomNumber:
            print("Incorrect! The correct number is higher.")

        else:
            print("Incorrect! The correct number is lower.")

    except ValueError:
        print("Invalid input! Please enter a whole number.")

print("\n===== GAME COMPLETED =====")
