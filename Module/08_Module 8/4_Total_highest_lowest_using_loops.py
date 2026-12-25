"""
Finding Total, Highest, and Lowest Using Loops:
Instead of built-in sum(), max(), and min(), you can compute them yourself with a loop:
- Start 'total' at 0 and add each number.
- Start 'highest' and 'lowest' with the FIRST element of the list,
  then update them whenever a bigger or smaller number is found.
"""

marks = [75, 90, 69, 88, 95, 62]
print("Marks:", marks)

# Initialize starting values
total = 0
highest = marks[0]
lowest = marks[0]

# Loop through every mark
for m in marks:
    total += m           # Add current mark to running total
    if m > highest:      # Update highest if current mark is bigger
        highest = m
    if m < lowest:       # Update lowest if current mark is smaller
        lowest = m

print("Total marks:", total)
print("Highest mark:", highest)
print("Lowest mark:", lowest)
