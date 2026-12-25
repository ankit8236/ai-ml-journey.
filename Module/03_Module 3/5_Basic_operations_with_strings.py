"""
Basic Operations with Strings:
A string is a sequence of characters written inside single ('...') or double ("...") quotes.

Common basic operations:
1. Concatenation (+)  -> Joining two strings together
2. Repetition (*)     -> Repeating a string multiple times
3. Indexing ([i])     -> Getting a single character (starts at 0; -1 is last)
4. Slicing ([a:b])    -> Getting a part of the string from index a up to b-1
"""

# we are gonna do some Basic operations in strings like index, slicing etc
str1 = "Hello"
str2 = "World"

# 1. Concatenation
greeting = str1 + " " + str2
print(greeting)          # Output: Hello World

# 2. Repetition
echo = "Hi! " * 3
print(echo)              # Output: Hi! Hi! Hi!

# 3. Indexing & Slicing
word = "Python"
print(word[0])           # First character: 'P'
print(word[-1])          # Last character: 'n'
print(word[0:4])         # Slicing from index 0 up to 4: 'Pyth'