"""
Nested Lists in Python:
A nested list is a list that contains other lists inside it (like a table or matrix).

How it is written and assigned:
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]

How it is used:
Use two pairs of square brackets:
    nested_list[row_index][column_index]
"""

# Example 1: Student records stored as a nested list
students = [
    ["Ankit", 20, 88],
    ["Kanak", 19, 92],
    ["Anoop", 21, 85]
]

print("All students:", students)
print("First student record:", students[0])
print("First student's name:", students[0][0])
print("Second student's marks:", students[1][2])

# Example 2: A 2D number matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Center element (row 1, col 1):", matrix[1][1])  # Output: 5
print("Bottom-right element:", matrix[2][2])           # Output: 9
