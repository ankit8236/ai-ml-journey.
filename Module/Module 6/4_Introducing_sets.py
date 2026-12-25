"""
Introducing Sets in Python:
A set is an unordered collection of UNIQUE items (duplicates are automatically removed).
Sets do NOT support indexing because items have no fixed order.

How it is written and assigned:
    my_set = {item1, item2, item3}
    empty_set = set()   # Note: {} creates an empty DICTIONARY, not a set!

How it is used:
Use sets when you want to remove duplicates or quickly check membership.
"""

# Creating a set (duplicate values like 20 and 30 are removed automatically)
numbers = {10, 20, 30, 20, 40, 30}
print("Set of numbers:", numbers, "| Type:", type(numbers))

# Converting a list with duplicates into a set to remove duplicates
names = ["Ankit", "Kanak", "Ankit", "Anoop", "Kanak"]
unique_names = set(names)
print("Original list:", names)
print("Unique names set:", unique_names)

# Creating an empty set correctly
empty_set = set()
print("Empty set:", empty_set, "| Type:", type(empty_set))
