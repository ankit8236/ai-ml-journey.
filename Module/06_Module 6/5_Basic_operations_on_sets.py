"""
Basic Operations on Sets:
Since sets are mutable, you can add and remove elements from them.

Common methods:
1. add(item)      -> Adds a single item to the set
2. update(items)  -> Adds multiple items from a list/set/tuple
3. remove(item)   -> Removes 'item' (raises KeyError if not found)
4. discard(item)  -> Removes 'item' (NO error if not found)
5. pop()          -> Removes and returns an arbitrary item
6. in / not in    -> Fast membership check
"""

subjects = {"Math", "Science", "English"}
print("Original set:", subjects)

# 1. add() - add one item
subjects.add("Python")
print("After add('Python'):", subjects)

# 2. update() - add multiple items
subjects.update(["History", "Art"])
print("After update:", subjects)

# 3. remove() - removes an existing item
subjects.remove("Art")
print("After remove('Art'):", subjects)

# 4. discard() - safely ignores missing items
subjects.discard("Geography")  # Does not raise an error
print("After discard('Geography'):", subjects)

# 5. Membership check
print("Is 'Python' in subjects?", "Python" in subjects)
print("Total subjects:", len(subjects))
