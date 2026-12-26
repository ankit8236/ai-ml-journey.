import re 

text = "Meeting on 12-03-2026, follow-up on 19-03-2026, call 9876543210 or 9123456780, deadline is 31-03-2026, room 204"

pat = r"\d+-\d+-\d+"
pat2 = r"\d{10}"
pat_complie = re.compile(pat)
pat2_compile = re.compile(pat2)

# complie simply complie the pattern so i don't have to write the pattern again and again 

date = re.findall(pat_complie,text)
Phone_num = re.findall(pat2_compile, text)
print(date, Phone_num)

with open("08_text_file", "rt") as fh:
    data = fh.read()

match_date= re.finditer(pat_complie, data)
match_num = re.finditer(pat2_compile,data)

# as we see above do not write the pattern agin and use the complie instead

for match_d in match_date:
    print(match_d)

for match_p in match_num:
    print(match_p)