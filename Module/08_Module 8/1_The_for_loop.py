"""
The for Loop in Python:
A 'for' loop is used to repeat a block of code for every item in a sequence
(such as a list, tuple, string, or range).

Syntax / How it is written:
    for item in sequence:
        # code runs once for each item

How it is used:
Python automatically assigns each element of 'sequence' to 'item' one by one.
"""

# Example 1: Loop through a list of friends
friends = ["Ankit", "Anoop", "Kanak"]
for friend in friends:
    print(f"Hello {friend}, good morning!")

print("---")

# Example 2: Loop through a list of numbers and print their squares
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(f"Square of {num} is {num ** 2}")
