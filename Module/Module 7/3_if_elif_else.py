"""
The if-elif-else Statement:
'if-elif-else' checks multiple conditions one by one from top to bottom.
As soon as one condition is True, Python runs that block and skips the rest.
If NONE are True, the 'else' block runs.

Syntax / How it is written:
    if condition1:
        ...
    elif condition2:
        ...
    else:
        ...
"""

# Simple grade calculator
marks = int(input("Enter your marks (0-100): "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 33:
    print("Grade: C (Pass)")
else:
    print("Grade: F (Fail)")
