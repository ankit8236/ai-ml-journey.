"""
for Loops with Strings and Dictionaries:
- Looping over a string goes through it one character at a time.
- Looping over a dictionary gives its keys by default.
- Use .values() to loop through values, or .items() to loop through both keys and values.

Syntax:
    for ch in my_string:
        ...
    for key, value in my_dict.items():
        ...
"""

# 1. for loop with a string
word = "Python"
print("Characters in 'Python':")
for ch in word:
    print(ch)

print("---")

# 2. for loop with a dictionary
student = {
    "name": "Ankit",
    "roll_no": 3,
    "city": "Sonipat"
}

print("Looping through keys:")
for key in student:
    print(key, "->", student[key])

print("\nLooping through key-value pairs using .items():")
for key, value in student.items():
    print(f"{key}: {value}")
