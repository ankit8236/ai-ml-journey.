"""
Exercise: Loops and Dictionaries
Problem:
Given a dictionary of student names and their marks:
1. Print each student's name and marks.
2. Calculate the class average.
3. Find the student with the highest marks (topper).

Concepts used:
- for key, value in dict.items()
- running total and max comparison inside a loop
"""

students = {
    "Ankit": 85,
    "Kanak": 92,
    "Anoop": 78,
    "Rahul": 88
}

total = 0
topper_name = ""
topper_marks = -1

# Loop through each student and their marks
for name, marks in students.items():
    print(f"{name}: {marks}")
    total += marks
    if marks > topper_marks:
        topper_marks = marks
        topper_name = name

average = total / len(students)
print("---")
print(f"Class average: {average:.2f}")
print(f"Topper: {topper_name} with {topper_marks} marks!")
