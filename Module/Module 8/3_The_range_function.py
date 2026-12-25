"""
The range() Function:
range() generates a sequence of numbers, most commonly used with 'for' loops.

Syntax / How it is written:
    range(stop)              -> 0 to stop-1
    range(start, stop)       -> start to stop-1
    range(start, stop, step) -> start to stop-1, jumping by step

Important: The 'stop' value is NEVER included!
"""

# 1. range(stop)
print("range(5):")
for i in range(5):
    print(i, end=" ")
print("\n")

# 2. range(start, stop)
print("range(1, 6):")
for i in range(1, 6):
    print(i, end=" ")
print("\n")

# 3. range(start, stop, step) - even numbers from 2 to 10
print("Even numbers (2 to 10):")
for i in range(2, 11, 2):
    print(i, end=" ")
print("\n")

# 4. Counting backwards using negative step
print("Countdown:")
for i in range(5, 0, -1):
    print(i, end=" ")
print("Go!")
