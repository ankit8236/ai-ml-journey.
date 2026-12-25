"""
Recursive is a process in which a function 
calls itself till a certain condition is not met
Factorial of n! = n * (n - 1) * (n - 2)..... 2 * 1
such as: 4! = 4 * 3 * 2 * 1
""" 
# This program compares calculating a factorial iteratively (with a while loop)
# and recursively (by having the function call itself).

# this is without Recursive functions

def fact(num):  # Iterative factorial using a while loop
    factorial = 1
    while num > 1:
        factorial *= num
        num -=1

    return factorial

n = int(input("Enter your number: "))  # Read a number from the user (not printed in this section)


# with Recursive functions
""" 
There are 2 part of any Recursive functions
1. Base/terminal condition
2. recurstive condition
factorial can be written as..
n! = n * (n - 1) * (n - 2).....2 * 1
   = n * (n - 1)!
   = n * (n - 1) * (n - 2)
"""

def fact(num):  # Recursive factorial (replaces the earlier fact function)
    if num == 1:  # Base condition: stops recursion when num reaches 1
        return  1
    else:  # Recursive condition: multiplies num by factorial of (num - 1)
        factorial = num * fact(num - 1)
        return factorial

n = int(input("Enter your number: "))  # Read a number from the user

print(f"The factorial of {n} is {fact(n)}")  # Call recursive fact() and print the result