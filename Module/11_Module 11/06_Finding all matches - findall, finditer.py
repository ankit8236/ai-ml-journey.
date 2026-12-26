import re 

s1 = """Order 4521 shipped on 2026-12-24 to anoop61i@example.com." 
 Call 98765-43210 or write to help@shop.in. Order 4522 is pending. Order 76623678476"""

pat = r"\w+@\w+[.]\w+" # match() check the starting of the str
match_obj = re.match(pat, s1)
print(match_obj)

pat = r"\w+@\w+[.]\w+" # findall() final the matches
match_obj = re.findall(pat, s1)
print(match_obj)

pat = r"Order (\b\d{4,8}\b)" # \b set boundry like digit must btw 4 to 8
match_obj_iter = re.finditer(pat, s1) # finditer find all the matches and print seperatly

for matches in match_obj_iter:
    print(matches)

