"""
The input() Function:
input() is a built-in Python function used to take input from the user through the keyboard.

Important rule:
input() ALWAYS returns the entered data as a string (str), even if the user types a number.
To do math with the input, convert it using int() or float().

Syntax / How it is written:
    variable = input("Prompt message: ")
    number = int(input("Enter a number: "))
    price = float(input("Enter price: "))
"""

# Taking string input (name) from the user
name = input("Enter your name: ")
print("Hello", name, "!")

# Taking integer input using int() around input()
age = int(input("Enter your age: "))
print("Next year your age will be:", age + 1)

# Taking two numbers and adding them
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Sum is:", num1 + num2)
