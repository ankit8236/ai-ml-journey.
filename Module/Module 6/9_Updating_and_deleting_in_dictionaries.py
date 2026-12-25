"""
Updating and Deleting in Dictionaries:
Dictionaries are mutable, so you can easily add new key-value pairs,
update existing values, or delete entries.

How it is done:
- Add / Update single key : d["key"] = value
- Update multiple keys    : d.update({"key1": val1, "key2": val2})
- Delete by key (del)     : del d["key"]
- Remove and return (pop) : val = d.pop("key")
- Clear everything        : d.clear()
"""

student = {
    "name": "Ankit",
    "age": 20,
    "city": "Sonipat"
}
print("Original:", student)

# 1. Adding a new key-value pair
student["course"] = "Python"
print("After adding course:", student)

# 2. Updating an existing key's value
student["age"] = 21
print("After updating age:", student)

# 3. Updating multiple keys at once using update()
student.update({"city": "Delhi", "grade": "A"})
print("After update():", student)

# 4. Removing a key using pop() (returns the removed value)
removed_grade = student.pop("grade")
print("Removed grade:", removed_grade)
print("After pop('grade'):", student)

# 5. Deleting a key using del
del student["course"]
print("After del student['course']:", student)
