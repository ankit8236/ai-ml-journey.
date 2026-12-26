import re


msg = "or bhai tune page 3.11,3.64 padh liya kl test mey aayega or 6.12, 8.444 likhna h"

match_obj = re.search(pattern="[0-9][0-9]", string = msg )
print(match_obj)

match_obj = re.search(pattern="[0-9][0-9]", string ="test 6.12")
print(match_obj)

match_obj = re.search(pattern="[0-9][0-9][0-9]", string =msg)
print(match_obj)

match_obj = re.search(pattern="[0-9].[0-9][0-9]", string =msg)
print(match_obj)