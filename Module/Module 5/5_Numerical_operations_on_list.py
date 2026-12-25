"""
Numerical Operations on List Elements:
Python has built-in functions that work directly on lists of numbers.

Common numerical functions:
- sum(list) -> Total of all elements
- min(list) -> Smallest element
- max(list) -> Largest element
- len(list) -> Number of elements (useful to calculate average: sum / len)

How it is used:
Store numeric values in a list and pass the list directly to sum(), min(), max(), len().
"""

marks = [75, 90, 69, 85, 81]
print("Marks:", marks)

# Calculating total, lowest, highest, and average
total = sum(marks)
lowest = min(marks)
highest = max(marks)
average = total / len(marks)

print(f"Total marks: {total}")
print(f"Lowest mark: {lowest}")
print(f"Highest mark: {highest}")
print(f"Average mark: {average:.2f}")
