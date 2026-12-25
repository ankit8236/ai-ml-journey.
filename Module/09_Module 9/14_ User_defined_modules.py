# 2. User-defined Modules (Created by the programmer)
# This program shows two simple examples of functions that can be placed inside
# user-defined module files (like calculator.py and greeting.py) and called.

# Example 1:
# File: calculator.py
def add(a, b):  # Returns the sum of a and b
    return a + b
print(add(1,2))  # Calls add(1, 2) and prints 3


# Example 2:
# File: greeting.py
def hello():  # Returns a greeting string
    return "Hello, Bro!"
print(hello())  # Calls hello() and prints "Hello, Bro!"

