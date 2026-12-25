"""
Basic Operations on Tuples:
Even though tuples cannot be changed, you can still inspect and combine them.

Common tuple operations:
1. Indexing & Slicing   -> t[0], t[1:3]
2. Concatenation (+)    -> Joins two tuples into a NEW tuple
3. Repetition (*)       -> Repeats tuple items
4. Membership (in)      -> Checks if an item exists
5. count() & index()    -> Counts occurrences / finds first index of a value
6. len(), min(), max(), sum() -> Works on numeric tuples
"""

t1 = (10, 20, 30, 20, 40)
t2 = (50, 60)

# 1. Slicing
print("Slice t1[1:4]:", t1[1:4])

# 2. Concatenation and Repetition
print("Concatenated:", t1 + t2)
print("Repeated:", t2 * 2)

# 3. Membership
print("Is 30 in t1?", 30 in t1)
print("Is 99 in t1?", 99 in t1)

# 4. count() and index()
print("Count of 20:", t1.count(20))
print("Index of 30:", t1.index(30))

# 5. Numeric built-in functions
print("Length:", len(t1), "| Min:", min(t1), "| Max:", max(t1), "| Sum:", sum(t1))
