import re

text = "Welcome to python class"
new_text = re.sub(r"\s","__",text)
print(new_text)