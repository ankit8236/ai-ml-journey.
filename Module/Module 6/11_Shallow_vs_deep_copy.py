"""
Shallow Copy vs Deep Copy in Python:
When copying collections that contain nested lists/dicts (objects inside objects):

1. Shallow Copy (copy.copy(obj) or obj.copy()):
   - Creates a new outer list/dict.
   - Inner (nested) objects are STILL SHARED between original and copy.
   - Changing a nested item changes BOTH original and shallow copy!

2. Deep Copy (copy.deepcopy(obj)):
   - Creates a completely independent copy of BOTH outer and inner objects.
   - Changing a nested item in the deep copy does NOT affect the original.

How it is used:
    import copy
    s_copy = copy.copy(original)
    d_copy = copy.deepcopy(original)
"""

import copy

original = [[1, 2], [3, 4]]

# Creating shallow copy and deep copy
shallow_copy = copy.copy(original)
deep_copy = copy.deepcopy(original)

# Modify an INNER (nested) element in shallow_copy
shallow_copy[0][0] = 99
print("After changing shallow_copy[0][0] to 99:")
print("  original:    ", original)       # ALSO changed to 99!
print("  shallow_copy:", shallow_copy)
print("  deep_copy:   ", deep_copy)      # Unchanged!

# Modify an INNER element in deep_copy
deep_copy[1][1] = 777
print("\nAfter changing deep_copy[1][1] to 777:")
print("  original:    ", original)       # Original stays safe!
print("  deep_copy:   ", deep_copy)
