"""
String Operations: count(), Case Methods, and startswith() / endswith():
Built-in string methods make it easy to inspect and change the format of text.

1. count(sub)      -> Counts how many times 'sub' appears in the string
2. Case methods:
   - upper()       -> Converts all characters to UPPERCASE
   - lower()       -> Converts all characters to lowercase
   - title()       -> Capitalizes The First Letter Of Every Word
   - capitalize()  -> Capitalizes only the first letter of the string
3. startswith(prefix) / endswith(suffix):
   Returns True if the string starts/ends with the given text, else False.
"""

text = "hello ankit, python is fun and python is easy"

# 1. count()
print("Count of 'python':", text.count("python"))
print("Count of 'a':", text.count("a"))

# 2. Case conversion methods
print("upper():     ", text.upper())
print("lower():     ", text.lower())
print("title():     ", text.title())
print("capitalize():", text.capitalize())

# 3. startswith() and endswith()
print("Starts with 'hello'?", text.startswith("hello"))
print("Starts with 'Hello'?", text.startswith("Hello"))  # Case-sensitive!
print("Ends with 'easy'?   ", text.endswith("easy"))
