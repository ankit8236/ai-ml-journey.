"""
Type Conversion to Boolean (bool):
bool(value) converts any value into True or False.

How it is written:
    boolean_outcome = bool(value)

Rules:
- Falsy values (become False): 0, 0.0, "" (empty string), None, empty list/tuple/dict/set
- Truthy values (become True): Almost everything else (any non-zero number or non-empty string)
"""

# Falsy examples
print(bool(0))        # False
print(bool(0.0))      # False
print(bool(""))       # False (Empty string)
print(bool(None))     # False

# Truthy examples
print(bool(5))        # True
print(bool(-1))       # True (Negative numbers are Truthy!)
print(bool("Hello"))  # True