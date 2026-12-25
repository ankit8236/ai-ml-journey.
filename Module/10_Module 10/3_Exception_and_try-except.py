# This program demonstrates basic exception handling using try and except.
# It divides two numbers entered by the user and handles division by zero
# (ZeroDivisionError) and non-numeric input (ValueError).

try:  # Code that might raise an error goes inside try
    a = int(input("Enter first number: "))  # Read first integer
    b = int(input("Enter second number: "))  # Read second integer

    result = a / b  # Perform division
    print("Result:", result)

except ZeroDivisionError:  # Runs if the user tries to divide by 0
    print("Cannot divide by zero!")

except ValueError:  # Runs if the user enters something that is not an integer
    print("Please enter numbers only!")