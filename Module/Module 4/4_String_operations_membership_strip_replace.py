"""
String Operations: Membership, strip(), and replace():
These operations help you check, clean, and modify text inside strings.

1. Membership operators (in, not in):
   Check whether a word or character exists inside a string. Returns True or False.
2. strip(), lstrip(), rstrip():
   Remove extra whitespace (or specified characters) from both ends / left / right.
3. replace(old, new):
   Replaces occurrences of 'old' text with 'new' text.
   Note: Strings are immutable, so replace() returns a NEW string.
"""

# 1. Membership operators (in / not in)
message = "Hello Ankit, welcome to Python"
print("Ankit" in message)       # True
print("Java" in message)        # False
print("Java" not in message)    # True

# 2. strip(), lstrip(), rstrip()
raw_name = "   Ankit   "
print("Original:", repr(raw_name))
print("strip(): ", repr(raw_name.strip()))    # Removes spaces from both sides
print("lstrip():", repr(raw_name.lstrip()))   # Removes spaces from left side only
print("rstrip():", repr(raw_name.rstrip()))   # Removes spaces from right side only

# 3. replace()
updated_message = message.replace("Python", "Programming")
print("Before replace:", message)
print("After replace: ", updated_message)
