import re 

s1 = """Order 4521 shipped on 2026-12-24 to anoop61i@example.com." 
 Call 98765-43210 or write to help@shop.in. Order 4522 is pending."""

pat = r"^\w{7}" # ^ it check form the start
match_obj = re.search(pat, s1)
print(match_obj)

pat = r"\w{7}[.]$" # $ it check form the last
match_obj = re.search(pat, s1)
print(match_obj)


pat = r"(com|in)" # () it is a grp like com or in 
match_obj = re.search(pat, s1)
print(match_obj)

pat = r"[com]" # it is like c or o or m which come 1st will be print
match_obj = re.search(pat, s1)
print(match_obj)