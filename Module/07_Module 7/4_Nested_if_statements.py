"""
Nested if Statements:
A nested 'if' is an 'if' statement placed INSIDE another 'if' or 'else' block.
It is used when you need to check a second condition only after the first one is True.

Syntax / How it is written:
    if outer_condition:
        if inner_condition:
            # runs when BOTH are True
        else:
            # runs when outer is True, inner is False
"""

# Check driving eligibility based on age and license
age = int(input("Enter your age: "))

if age >= 18:
    # First condition passed (user is 18 or older)
    has_license = input("Do you have a driving license? (yes/no): ").lower()
    if has_license == "yes":
        print("You can legally drive!")
    else:
        print("You are old enough, but you need a driving license first.")
else:
    # First condition failed (under 18)
    print("You are too young to drive.")
