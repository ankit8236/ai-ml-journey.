"""
The if Block in Python:
An 'if' statement runs a block of code ONLY when a condition is True.
If the condition is False, Python simply skips the indented block.

Syntax / How it is written:
    if condition:
        # indented code runs only if condition is True

Important:
Python uses indentation (4 spaces) to know which lines belong inside the if block.
"""

# Take marks from the user
marks = int(input("Enter your marks (0-100): "))

# Runs ONLY if marks are 33 or more
if marks >= 33:
    print("Congratulations! You passed the exam.")

# This line is NOT indented, so it always runs
print("Result check complete.")
