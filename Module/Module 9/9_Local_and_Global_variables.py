# This program demonstrates the difference between global and local variable scope.
# Global variables can be accessed anywhere; local variables only exist inside their function.

# Global variable (can be used anywhere in the program)
name = "Anoop"

def greet():
    # Local variable (only works inside this function)
    message = "Welcome!"

    print(name)      # Accessing global variable
    print(message)   # Accessing local variable

greet()  # Call the function to print both name and message

print(name)          # Works because it's global
# print(message)     # Error! Local variable can't be accessed outside the function