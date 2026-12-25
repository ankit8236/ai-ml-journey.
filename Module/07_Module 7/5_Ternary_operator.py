"""
The Ternary Operator (Conditional Expression):
The ternary operator is a shortcut to write a simple if-else statement in ONE line.

Syntax / How it is written:
    value_if_true if condition else value_if_false

How it is used:
Great for assigning one of two values quickly without writing 4 lines of if-else.
"""

# Example 1: Check Pass or Fail in one line
marks = int(input("Enter your marks: "))
result = "Pass" if marks >= 33 else "Fail"
print(f"Result: {result}")

# Example 2: Find the larger of two numbers
a = 15
b = 25
bigger = a if a > b else b
print(f"Between {a} and {b}, the bigger number is {bigger}.")
