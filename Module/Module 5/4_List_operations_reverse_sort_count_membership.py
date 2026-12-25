"""
List Operations: reverse(), sort(), count(), and Membership:
1. reverse()     -> Reverses the order of items in place.
2. sort()        -> Sorts items in ascending order (use reverse=True for descending).
3. count(value)  -> Counts how many times 'value' appears in the list.
4. in / not in   -> Checks whether an item exists in the list (returns True/False).
"""

marks = [75, 90, 69, 90, 82]
print("Original marks:", marks)

# 1. reverse() - flips the list order
marks.reverse()
print("After reverse():", marks)

# 2. sort() - ascending and descending
marks.sort()
print("Sorted ascending:", marks)

marks.sort(reverse=True)
print("Sorted descending:", marks)

# 3. count() - count occurrences of 90
print("How many times 90 appears:", marks.count(90))

# 4. Membership (in / not in)
print("Is 82 in marks?", 82 in marks)
print("Is 100 in marks?", 100 in marks)
print("Is 100 not in marks?", 100 not in marks)
