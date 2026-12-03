import re

#\d -- gives all the digits seperately.  ['2', '5', '5']
#\d+ -- gives the full numbers.   ['25', '5']

text1 = "she is 25 year old and she is in her 5th year"
a = re.findall(r"\d+",text1)
print(a)

text2 = "My car is defender"
#pattern1 = re.search(r"d\w+",text2)
#print(pattern1)
pattern = r"c\w\w"  # 3 letter word startinig with c
match = re.search(pattern,text2)

if match:
    print(match.group(),match.start(),match.end())
#car 3 6