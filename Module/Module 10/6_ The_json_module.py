# This program demonstrates reading and updating a JSON file using Python's json module.
# It safely loads 'student.json' inside try/except blocks, and if successful,
# updates the dictionary with new age and city values and writes it back to the file.

import json  # Import built-in json module for working with JSON data

try:  # Try reading JSON data from 'student.json'
    with open("student.json", "r") as file:
        data = json.load(file)  # Parse JSON file into a Python dictionary

except FileNotFoundError:  # Runs if 'student.json' does not exist
    print("File does not exist!")

except json.JSONDecodeError:  # Runs if the file contains invalid JSON syntax
    print("Invalid JSON data!")

else:  # Runs only when JSON was loaded successfully
    print("JSON data loaded successfully!")
    print(data)

    # Update data
    data.update({
        "age": 22,
        "city": "Sonipat"
    })

    # Save updated data
    with open("student.json", "w") as file:
        json.dump(data, file, indent=4)  # Write updated dict back with 4-space indentation

    print("Data updated successfully!")