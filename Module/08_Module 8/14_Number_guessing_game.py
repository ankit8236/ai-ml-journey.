"""
Exercise: Number Guessing Game (Problem + Solution in One File)

PROBLEM STATEMENT:
Write a Python game where the computer picks a secret random number between 1 and 50.
The player tries to guess the number:
- If the guess is too high, print "Too high! Try again."
- If the guess is too low, print "Too low! Try again."
- If the guess is correct, congratulate the player and show how many attempts it took.
- Use a loop so the player can keep guessing until they win.

Concepts used:
- random.randint(1, 50)
- while True loop with break
- if-elif-else statements
- attempt counter variable
"""

import random

# SOLUTION:
secret_number = random.randint(1, 50)   # Computer picks a secret number from 1 to 50
attempts = 0                            # Tracks how many guesses the player makes

print("=========================================")
print("   Welcome to the Number Guessing Game!  ")
print("=========================================")
print("I have picked a number between 1 and 50.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1                       # Count this guess

    if guess < secret_number:
        print("Too low! Try a bigger number.\n")
    elif guess > secret_number:
        print("Too high! Try a smaller number.\n")
    else:
        print(f"Congratulations! You guessed {secret_number} correctly!")
        print(f"It took you {attempts} attempts.")
        break                           # Exit the loop when guessed correctly
