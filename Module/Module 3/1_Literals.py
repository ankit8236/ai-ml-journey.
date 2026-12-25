"""
Literals in Python:
A literal is a fixed, raw value written directly inside your code.
Instead of calculating it, you give the exact value straight to Python.

Common types of literals:
1. Numeric literals   -> integers (10), floats (3.14)
2. String literals    -> text inside quotes ("Ankit", 'Hello')
3. Boolean literals   -> True or False
4. Special literal    -> None (represents no value / empty)

How it is written and assigned:
    variable_name = literal_value
Example:
    age = 20
    name = "Ankit"
"""

# 1. Numeric literals
roll_no = 3             # Integer literal
percentage = 85.5       # Float literal

# 2. String literal
student_name = "Ankit"  # String literal using double quotes
city = 'Sonipat'        # String literal using single quotes

# 3. Boolean literals
is_passed = True        # Boolean True literal
has_failed = False      # Boolean False literal

# 4. Special literal
middle_name = None      # None literal means no value is assigned

# Printing all literals and their values
print("Student:", student_name, "| City:", city)
print("Roll No:", roll_no, "| Percentage:", percentage)
print("Passed:", is_passed, "| Failed:", has_failed)
print("Middle Name:", middle_name)
