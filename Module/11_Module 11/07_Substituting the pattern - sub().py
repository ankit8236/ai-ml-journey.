import re

str = "Order 66 shipped on day 12, but item 7 and item 408 are delayed, so call support at 5551234 today."

pat = r"\d+" #re.sub() is used to replace the str in the data
replacement = "NUM"  # count means no. o str to bhi replace
replace = re.sub(pat, replacement, str, count = 2)
print(replace)

pat = r"day"
replacement = "Day"  #flags is like a msg which tell the program what it should do while program is being executed 
replace = re.sub(pat, replacement,str,flags = re.IGNORECASE)
print(replace) # here is ignore the upper or lower case means even if day is wriiten as Day it still would have replace it 