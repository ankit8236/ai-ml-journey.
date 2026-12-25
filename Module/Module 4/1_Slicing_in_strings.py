"""
Slicing in Strings:
Slicing lets you extract a portion (substring) of a string using index positions.

Syntax / How it is written:
    string[start : stop : step]
- start -> Index where slicing begins (included). Default is 0.
- stop  -> Index where slicing stops (NOT included). Default is end of string.
- step  -> How many characters to skip each time. Default is 1.

How it is used:
- Indexing starts at 0 from the left.
- Negative indexing starts at -1 from the right.
- Using step = -1 reverses the string.
"""

text = "Hello Ankit"

# 1. Basic slicing (from index 0 up to 5, excluding 5)
print("First word:", text[0:5])

# 2. Omitting start or stop
print("From start to 5:", text[:5])
print("From index 6 to end:", text[6:])

# 3. Negative indexing slice
print("Last 5 characters:", text[-5:])

# 4. Using step value
print("Every 2nd character:", text[::2])

# 5. Reversing a string using slicing
print("Reversed string:", text[::-1])
