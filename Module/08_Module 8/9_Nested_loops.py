"""
Nested Loops in Python:
A nested loop is a loop placed INSIDE another loop.
For every 1 turn of the OUTER loop, the INNER loop runs completely from start to finish.

Syntax / How it is written:
    for i in range(rows):
        for j in range(cols):
            # inner loop body
"""

# Example 1: Simple coordinate pairs
print("Row and Column pairs:")
for i in range(1, 4):           # Outer loop runs 3 times (1, 2, 3)
    for j in range(1, 4):       # Inner loop runs 3 times for EACH i
        print(f"({i},{j})", end=" ")
    print()                     # Move to the next line after inner loop finishes

print("---")

# Example 2: Multiplication tables from 1 to 3
for num in range(1, 4):
    print(f"Table of {num}:")
    for mul in range(1, 6):
        print(f"  {num} x {mul} = {num * mul}")
