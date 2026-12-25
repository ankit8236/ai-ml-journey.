"""
Arithmetic & Assignment Operators:
Arithmetic operators perform math calculations:
    +, -, *, /, // (floor division), % (remainder), ** (power)

Assignment operators assign or update a variable's value:
    =, +=, -=, *=, /=, //=, %=, **=
Example:
    score += 10  is the short form of  score = score + 10
"""

# Arithmetic Operators
a = 10
b = 3

print(a / b)   # Normal Division: 3.3333333333333335
print(a // b)  # Floor Division: 3
print(a % b)   # Modulo (Remainder): 1
print(a ** b)  # Exponentiation (10 to the power of 3): 1000

# Assignment Operators
score = 50
score += 10    # Equivalent to: score = score + 10
print(score)   # 60

score *= 2     # Equivalent to: score = score * 2
print(score)   # 120