r"""
Escape Sequences in Python:
An escape sequence is a special character combination starting with a backslash (\)
used inside strings to represent characters that are hard to type directly.

Common escape sequences:
    \n -> New line
    \t -> Tab space
    \\ -> Prints a single backslash
    \" -> Double quote inside double-quoted string
    \' -> Single quote inside single-quoted string

How it is used:
Write the escape sequence directly inside quotes wherever you want the formatting.
"""

# 1. \n - New line
print("Hello Ankit!\nWelcome to Python.")

# 2. \t - Tab spacing
print("Name\tAge\tCity")
print("Ankit\t20\tSonipat")

# 3. \" and \' - Quotes inside strings
print("He said, \"Python is easy!\"")
print('It\'s a wonderful day!')

# 4. \\ - Printing an actual backslash (useful for Windows file paths)
print("File path: C:\\Users\\Ankit\\Python")
