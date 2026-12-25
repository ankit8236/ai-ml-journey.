"""
List Operations: Slicing, Concatenation, Repetition, append(), and insert():
1. Slicing ([start:stop:step]) -> Extracts a portion of the list.
2. Concatenation (+)           -> Joins two lists into a new list.
3. Repetition (*)              -> Repeats list elements multiple times.
4. append(item)                -> Adds ONE item to the END of the list.
5. insert(index, item)         -> Adds an item at a specific index position.
"""

nums = [10, 20, 30, 40, 50]

# 1. Slicing
print("First 3 items:", nums[0:3])
print("From index 2 to end:", nums[2:])
print("Reversed using slicing:", nums[::-1])

# 2. Concatenation (+)
more_nums = [60, 70]
combined = nums + more_nums
print("Concatenated list:", combined)

# 3. Repetition (*)
repeated = [1, 2] * 3
print("Repeated list:", repeated)

# 4. append() - adds at the end
fruits = ["apple", "banana"]
fruits.append("mango")
print("After append('mango'):", fruits)

# 5. insert() - adds at a chosen index
fruits.insert(1, "orange")
print("After insert(1, 'orange'):", fruits)
