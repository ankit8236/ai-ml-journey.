"""
f-strings (Formatted String Literals):
An f-string lets you easily put variables or expressions directly inside a string.

Syntax / How it is written:
    f"Some text {variable_name} more text"
Put the letter f (or F) before the opening quote, and place variables inside { }.

How it is used:
- Cleaner and easier to read than using '+' concatenation or commas.
- You can also perform calculations inside { }, like {a + b}.
- You can format decimal numbers, like {percent:.2f}.
"""

# Variables holding student details
name = "Ankit"
age = 20
city = "Sonipat"
percent = 87.4567

# 1. Inserting variables inside an f-string
print(f"My name is {name}, I am {age} years old, and I live in {city}.")

# 2. Performing math inside an f-string
a = 10
b = 15
print(f"Addition of {a} and {b} is {a + b}.")

# 3. Formatting decimal values to 2 decimal places
print(f"Percentage: {percent:.2f}%")
