"""
List Operations: extend(), remove(), and pop():
These methods modify the list directly (in place).

1. extend(iterable) -> Adds all items from another list/iterable to the end.
2. remove(value)    -> Removes the FIRST occurrence of the specified value.
3. pop(index)       -> Removes and RETURNS the item at 'index'.
                       If no index is given, pop() removes the last item.
"""

fruits = ["apple", "banana", "mango", "banana"]
print("Original list:", fruits)

# 1. extend() - adds multiple items from another list
extra_fruits = ["grapes", "kiwi"]
fruits.extend(extra_fruits)
print("After extend:", fruits)

# 2. remove() - removes the first matching value
fruits.remove("banana")
print("After remove('banana'):", fruits)

# 3. pop() - removes by index (default: last item) and returns it
last_item = fruits.pop()
print("Popped last item:", last_item)
print("List after pop():", fruits)

second_item = fruits.pop(1)
print("Popped item at index 1:", second_item)
print("Final list:", fruits)
