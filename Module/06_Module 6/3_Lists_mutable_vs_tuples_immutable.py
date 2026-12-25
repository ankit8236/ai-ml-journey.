"""
Lists are Mutable, Tuples are Immutable:
- Mutable (Lists): You CAN change, add, or remove items after creation.
- Immutable (Tuples): You CANNOT change, add, or remove items after creation.
  Trying to change a tuple element raises a TypeError.

How it is used:
- Use a list [...] when your data will change (shopping cart, student marks).
- Use a tuple (...) when your data should stay protected (date of birth, coordinates).
"""

# 1. List is MUTABLE - we can modify elements
my_list = [10, 20, 30]
print("Original list:", my_list)

my_list[1] = 200          # Changing index 1 works!
my_list.append(40)        # Adding a new item works!
print("Modified list:", my_list)

# 2. Tuple is IMMUTABLE - modifying elements causes an error
my_tuple = (10, 20, 30)
print("Original tuple:", my_tuple)

try:
    my_tuple[1] = 200     # Python will raise TypeError here
except TypeError as err:
    print("Error! Cannot change a tuple:", err)
