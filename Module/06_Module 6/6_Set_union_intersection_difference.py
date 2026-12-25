"""
Set Operations: Union, Intersection, and Difference:
Python sets support standard math set operations:

1. Union (A | B or A.union(B)):
   All unique elements from BOTH sets combined.
2. Intersection (A & B or A.intersection(B)):
   Only elements that are COMMON to both sets.
3. Difference (A - B or A.difference(B)):
   Elements that are in A, but NOT in B.
"""

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Set A:", set_a)
print("Set B:", set_b)

# 1. Union (all unique elements)
print("Union (A | B):       ", set_a | set_b)
print("Union (method):      ", set_a.union(set_b))

# 2. Intersection (common elements)
print("Intersection (A & B):", set_a & set_b)
print("Intersection(method):", set_a.intersection(set_b))

# 3. Difference (in A only, not in B)
print("Difference (A - B):  ", set_a - set_b)
print("Difference (B - A):  ", set_b - set_a)
