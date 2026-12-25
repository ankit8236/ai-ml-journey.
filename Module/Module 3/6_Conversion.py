"""
Type Conversion (Type Casting) to int, float, and str:
Type conversion means changing a value from one data type to another.

How it is written and used:
    converted_value = int(value_to_convert)     # Converts to whole number
    converted_value = float(value_to_convert)   # Converts to decimal number
    converted_value = str(value_to_convert)     # Converts to text (string)
"""

# Convert to Integer
num_from_str = int("150")   # Converts text to number
num_from_flt = int(9.99)    # Truncates decimal, returns 9

# Convert to Float
flt_from_int = float(45)     # Returns 45.0
flt_from_str = float("3.14") # Returns 3.14

# Convert to String
str_from_num = str(1024)     # Returns text "1024"

print(num_from_str, type(num_from_str))
print(num_from_flt, type(num_from_flt))
print(flt_from_int, type(flt_from_int))
print(str_from_num, type(str_from_num))