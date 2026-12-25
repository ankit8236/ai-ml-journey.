"""
Star Patterns Using for Loops:
Printing star (*) patterns is a classic exercise for practicing nested loops
and range().

How it is used:
- Outer loop controls the number of ROWS.
- Inner loop (or string repetition '*' * i) controls how many STARS appear in each row.
"""

rows = 5

# 1. Right-angled triangle pattern
print("1. Right-angled triangle:")
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()

print()

# 2. Inverted triangle pattern
print("2. Inverted triangle:")
for i in range(rows, 0, -1):
    print("* " * i)

print()

# 3. Pyramid pattern
print("3. Pyramid:")
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = "* " * i
    print(spaces + stars)
