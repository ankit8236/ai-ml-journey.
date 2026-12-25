"""
Numeric Functions in Python:
Python provides built-in functions to work easily with numbers (int and float).

Common built-in numeric functions:
1. abs(x)       -> Returns the positive (absolute) value of x
2. pow(x, y)    -> Returns x raised to the power y (same as x ** y)
3. round(x, n)  -> Rounds float x to n decimal places
4. min(...)     -> Returns the smallest number
5. max(...)     -> Returns the largest number
6. sum(list)    -> Returns the total sum of numbers in a list/tuple

How it is used:
    result = function_name(number)
"""

# 1. abs() - removes negative sign
num = -25
print("Absolute value of -25:", abs(num))

# 2. pow() - calculates power
print("2 raised to power 4:", pow(2, 4))

# 3. round() - rounds decimal numbers
marks = 87.5678
print("Rounded to whole number:", round(marks))
print("Rounded to 2 decimals:", round(marks, 2))

# 4. min(), max(), and sum() with multiple numbers
scores = [75, 90, 69, 88]
print("Scores:", scores)
print("Lowest score:", min(scores))
print("Highest score:", max(scores))
print("Total score:", sum(scores))
