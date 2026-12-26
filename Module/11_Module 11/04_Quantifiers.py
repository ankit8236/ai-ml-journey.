import re 
s1 = """Order 4521 shipped on 2026-12-24 to anoop61i@example.com." 
 Call 98765-43210 or write to help@shop.in. Order 4522 is pending."""

pat = r"\w{3,5}"
match_obj = re.search(pat, s1)
print(match_obj)

pat = r"\w+" # + it represent 1 or more repetation of the previous pattern
match_obj = re.search(pat, s1)
print(match_obj)

pat = r"\w?" # ?  it represent 0 or 1 repetation of the previous pattern
tatch_obj = re.search(pat, s1)
print(match_obj)

pat = r"\w*" # * it represent 0 or more repetation of the previous pattern
match_obj = re.search(pat, s1)
print(match_obj)