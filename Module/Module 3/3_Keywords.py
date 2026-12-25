"""In Python, keywords are reserved words that have a specific, predefined
meaning and purpose. Because the Python interpreter uses them to understand 
the structure of your code, you cannot use them as variable names, function 
names, or any other identifiers."""
# example for, while,break,continue, pass,def etc

i = 0
for i in range(0,10): # for is used as keyword
    print(i)

#but you can't use keywords to assgin value or as a variable name
# for = 2 it will so error

import keyword
keyword.kwlist

"""['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 
'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except',
 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 
 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 
 'yield']"""
