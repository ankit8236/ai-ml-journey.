# This program demonstrates how a function returns a value using the 'return' keyword.
# It takes two numbers from the user, adds them inside add(), returns the result,
# and prints the sum using an f-string.

def add(num1, num2):  # Function that accepts two numbers and returns their sum
    result =  (num1 + num2)
    return result

val_1 = int(input("Enter your 1st number: "))  # First number from user
val_2 = int(input("Enter your 2nd number: "))  # Second number from user

val = add(val_1, val_2)  # Store the returned sum in 'val'
print(f"Addition of {val_1} and {val_2} is {val}")  # Display the result