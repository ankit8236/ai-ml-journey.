"""
The while Loop in Python:
A 'while' loop keeps repeating a block of code AS LONG AS its condition is True.

Syntax / How it is written:
    while condition:
        # code to repeat
        # update variable so condition eventually becomes False!

How it is used:
Use 'while' when you don't know in advance how many times the loop will run,
or when looping until a condition changes.
"""

# Example 1: Print numbers 1 to 5 using a while loop
count = 1
while count <= 5:
    print("Count:", count)
    count += 1      # IMPORTANT: update count, otherwise loop never stops!

print("---")

# Example 2: Multiplication table of 5 using while loop
n = 1
while n <= 10:
    print(f"5 x {n} = {5 * n}")
    n += 1
