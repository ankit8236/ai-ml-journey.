# This program demonstrates passing the output of one function as an argument to another.
# First add_1(num) adds 1 to the user's number, then sqr() squares that result.

# In python we can use function as an argument of another function
def add_1(number):  # Returns number + 1
    return number + 1\

def sqr(number):  # Returns the square of number
    return number **2

num = int(input("Enter your number: "))  # Read integer input from user
res = sqr(add_1(num))  # Pass add_1(num) directly into sqr()
print(f"Final answer is {res}")  # Display the final squared result