"""
Exercise: Rolling a Dice
Problem:
Simulate rolling a 6-sided dice repeatedly.
Ask the user if they want to roll again ('y' to roll, 'n' to quit).

Concepts used:
- random.randint(1, 6) to pick a face from 1 to 6
- while True loop with break to stop when the user quits
"""

import random

print("Welcome to the Dice Roller!")

while True:
    choice = input("Roll the dice? (y/n): ").lower()

    if choice == "y":
        dice = random.randint(1, 6)   # Pick random number between 1 and 6
        print(f"You rolled a {dice}!\n")
    elif choice == "n":
        print("Thanks for playing! Bye!")
        break
    else:
        print("Please enter 'y' or 'n'.\n")
