"""
The if-else Statement:
'if-else' lets your program choose between two paths:
- If the condition is True  -> run the 'if' block.
- If the condition is False -> run the 'else' block.

Syntax / How it is written:
    if condition:
        # runs when True
    else:
        # runs when False
"""

# Check whether a number is even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    # Remainder is 0 when divided by 2
    print(f"{num} is an Even number.")
else:
    # Remainder is not 0
    print(f"{num} is an Odd number.")
