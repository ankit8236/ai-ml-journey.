"""
Frozen Sets in Python (frozenset):
A frozenset is the IMMUTABLE version of a normal set.
Once created, you cannot add or remove items from a frozenset.

How it is written and assigned:
    fs = frozenset([item1, item2, item3])

How it is used:
- Supports union, intersection, difference, and membership checks (in).
- Does NOT support add(), remove(), or discard().
- Because it is immutable, a frozenset can be used as a dictionary key or inside another set.
"""

# Creating frozensets
fs1 = frozenset([1, 2, 3, 4])
fs2 = frozenset([3, 4, 5, 6])

print("Frozen set 1:", fs1, "| Type:", type(fs1))
print("Frozen set 2:", fs2)

# Read-only set operations work fine
print("Union:       ", fs1 | fs2)
print("Intersection:", fs1 & fs2)
print("Difference:  ", fs1 - fs2)
print("Is 2 in fs1? ", 2 in fs1)

# Modifying a frozenset raises an AttributeError
try:
    fs1.add(10)
except AttributeError as err:
    print("Error! Cannot modify frozenset:", err)
