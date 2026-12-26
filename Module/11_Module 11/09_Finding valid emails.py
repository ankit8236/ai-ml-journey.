import re 

with open("09_students_record", "rt") as fh:
    data = fh.read()

pat = r"\b[a-zA-Z][\w.]+@[\w-]+(?:\.[a-z]+)+, \d{10}\b"
match_data = re.finditer(pat, data )


for matches in match_data:
    print(matches)