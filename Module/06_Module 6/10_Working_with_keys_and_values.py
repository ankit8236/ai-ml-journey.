"""
Working with Keys and Values in Dictionaries:
Python dictionaries provide three useful view methods:

1. dict.keys()   -> Returns all keys in the dictionary
2. dict.values() -> Returns all values in the dictionary
3. dict.items()  -> Returns all (key, value) pairs as tuples

How it is used:
Convert them to list(...) if you want a regular list, or use them directly in loops
and membership checks (e.g., 'name' in student.keys()).
"""

marks = {
    "Math": 90,
    "Science": 75,
    "English": 82,
    "Python": 95
}

# 1. All keys
print("Keys:", list(marks.keys()))

# 2. All values
print("Values:", list(marks.values()))

# 3. All key-value pairs
print("Items:", list(marks.items()))

# 4. Checking if a key exists
print("Is 'Python' a key?", "Python" in marks.keys())
print("Is 'History' a key?", "History" in marks)

# 5. Calculating total and average from values()
total = sum(marks.values())
print(f"Total marks: {total}, Average: {total / len(marks):.2f}")
