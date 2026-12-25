"""
Introducing Tuples in Python:
A tuple is an ordered, immutable (unchangeable) collection of items.
Once created, you cannot add, remove, or change elements inside a tuple.

How it is written and assigned:
    my_tuple = (item1, item2, item3)
    single_item_tuple = (item1,)   # Comma is REQUIRED for a 1-item tuple!

How it is used:
Use tuples when data should stay fixed (like coordinates, RGB colors, or days of the week).
Access elements by index, just like lists.
"""

# Creating tuples
colors = ("red", "green", "blue")
numbers = (10, 20, 30, 40)
single = (5,)           # Notice the comma; without it, (5) is just an int

print("Colors:", colors, "| Type:", type(colors))
print("Numbers:", numbers)
print("Single-element tuple:", single, "| Type:", type(single))

# Accessing elements using indexing
print("First color:", colors[0])
print("Last color:", colors[-1])
print("Total colors:", len(colors))
