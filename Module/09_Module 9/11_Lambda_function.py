'''Lambda Function: A lambda function is an anonymous 
(nameless) function used to perform a 
simple operation in a single line of code.'''
# This program compares a normal def function (commented out) with a lambda function
# that adds 1 to a number and prints the result for input 3.

# simple function


'''
def add(a):
    return a +1 
print(add(3))'
'''

# lambda function/  syntax

'''
lamda argument : exxpression 
'''
fun = lambda a : a + 1  # Single-line anonymous function that returns a + 1
print(fun(3))  # Calls fun with 3 and prints 4
