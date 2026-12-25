"""
Comparison & Logical Operators:
Comparison operators compare two values and return True or False:
    == (equal), != (not equal), >, <, >=, <=

Logical operators combine or reverse True/False conditions:
    and -> True only if BOTH conditions are True
    or  -> True if AT LEAST ONE condition is True
    not -> Flips True to False and False to True
"""

# Comparison Operators
x = 15
y = 20
print(x > y)   # False
print(x != y)  # True

# Logical Operators
has_ticket = True
has_id = False

# Both must be true
print(has_ticket and has_id) # False

# At least one must be true
print(has_ticket or has_id)  # True

# Inverting condition
print(not has_ticket)        # False