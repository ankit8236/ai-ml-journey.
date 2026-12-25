"""
Infinite while Loops:
An infinite loop uses 'while True:' so its condition is ALWAYS True.
To avoid getting stuck forever, you MUST include a 'break' statement inside
to exit when the user is done or a target condition is met.

Syntax / How it is written:
    while True:
        # code runs repeatedly
        if stop_condition:
            break
"""

# Keep asking the user for input until they type 'exit'
print("Type anything and I will repeat it. Type 'exit' to stop.")

while True:
    text = input("Enter text: ")
    if text.lower() == "exit":
        print("Goodbye!")
        break       # Exit the infinite loop
    print("You typed:", text)
