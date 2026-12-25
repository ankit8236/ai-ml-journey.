# This program demonstrates searching inside a string using three approaches:
# 1. The 'in' membership operator to check if "haal" is present
# 2. The string .find() method to get the starting index of "6"
# 3. The re.search() function from the built-in regex ('re') module to find a match object for "6"

import re  # Import the built-in Regular Expressions module
message = " hello bhaii kya haal tere, sub badhiya na ??, 6, 6.4, 7.8"
print("haal" in message)  # Returns True if "haal" is inside message
print(message.find("6"))  # Returns the index position of the first "6"
match = re.search(pattern="6", string=message)  # Search for pattern "6" using regex
print(match)  # Print the Match object (or None if not found)