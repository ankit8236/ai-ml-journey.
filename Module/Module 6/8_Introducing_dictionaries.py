"""
Introducing Dictionaries in Python:
A dictionary stores data in key-value pairs (like a real dictionary: word -> meaning).
Keys must be unique and immutable; values can be any data type.

How it is written and assigned:
    my_dict = {"key1": value1, "key2": value2}

How it is used:
- Access a value using its key: my_dict["key1"]
- Safer access with get(): my_dict.get("key1", default_value)
"""

# Creating a dictionary for a student
student = {
    "name": "Ankit",
    "roll_no": 3,
    "city": "Sonipat",
    "marks": 88.5
}

print("Student dictionary:", student)
print("Type:", type(student))

# Accessing values by key
print("Name:", student["name"])
print("City:", student["city"])

# Safely accessing a key using .get() (avoids KeyError if key is missing)
print("Marks:", student.get("marks"))
print("Phone:", student.get("phone", "Not available"))
