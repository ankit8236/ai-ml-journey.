import re

s1 = "Python is a easy language to learn. Python3.14 is the current model"

pat = r"[A-Z][a-z][a-z][a-z][a-z][a-z]\d[.]\d" # \d represent [0-9]
match_obj = re.search(pat, s1) # \D it represent non- digit
print(match_obj)

"""
\s it represent space after the string
\S it represent non space after the string expect \n and \t

\w it represent [A-Z], [a-z], [0-1] or _
\W it represent !,@,#,$,% etc or \n and \t
"""