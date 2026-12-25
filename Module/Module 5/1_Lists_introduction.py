"""
Introduction to Lists in Python:
A list is an ordered, mutable (changeable) collection that can store multiple items
in a single variable. A list can contain numbers, strings, booleans, or mixed types.

How it is written and assigned:
    my_list = [item1, item2, item3]

How it is used:
- Access items by index starting at 0 (or -1 for the last item).
- Check total number of items using len(my_list).
- Change an item directly because lists are mutable: my_list[0] = new_value.
"""

# Creating lists
friends = ["Ankit", "Anoop", "Kanak"]      # List of strings
marks = [90, 75, 88, 69]                   # List of integers
mixed = ["Ankit", 20, 85.5, True]          # List with mixed data types

print("Friends:", friends, "| Type:", type(friends))
print("Marks:", marks)
print("Mixed list:", mixed)

# Accessing elements using indexing
print("First friend:", friends[0])
print("Last friend:", friends[-1])

# Length of a list
print("Total subjects:", len(marks))

# Updating an item (lists are mutable)
marks[1] = 80
print("Updated marks:", marks)
