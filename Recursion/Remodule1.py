import re 

text = "python is easy to learn and python"
a = re.search("python",text)
print(a)
#re.search -- checks only the first match and returns it.

b = re.findall("python",text)
print(b)
# returns the elements we searched as a list of elements. 
# does not stop after the first match.
if a:
    print("match found")
else:
    print("match not found")


print("text:",a.group())     #python
print("starting index:",a.start())     #0
print("ending index:",a.end())     #6
print(a.span())      #range of the text we searched (0, 6)
