"""
Exercise: Lists and Loops
Problem:
Given a list of numbers, separate them into two new lists:
- even_numbers (divisible by 2)
- odd_numbers (not divisible by 2)
Also count how many even and odd numbers there are.

Concepts used:
- for loop to visit every number
- if-else with modulo (%) operator
- list.append() to build new lists
"""

numbers = [12, 7, 25, 40, 33, 18, 9, 50]
even_numbers = []
odd_numbers = []

# Check each number in the list
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)   # Add to even list
    else:
        odd_numbers.append(num)    # Add to odd list

print("Original list:", numbers)
print(f"Even numbers ({len(even_numbers)}):", even_numbers)
print(f"Odd numbers ({len(odd_numbers)}):", odd_numbers)
