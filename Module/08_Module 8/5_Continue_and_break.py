"""
continue and break Statements:
These keywords control the flow inside 'for' and 'while' loops:

1. continue -> Skips the REST of the current iteration and jumps to the next loop step.
2. break    -> Immediately STOPS and exits the loop completely.
"""

# 1. Example of continue: skip number 3
print("Using continue (skipping 3):")
for i in range(1, 6):
    if i == 3:
        continue    # Skip printing 3
    print(i)

print("---")

# 2. Example of break: stop loop completely when 4 is reached
print("Using break (stopping at 4):")
for i in range(1, 6):
    if i == 4:
        break       # Exit the loop immediately
    print(i)

print("Loop ended.")
