#You are given n words and a number k.
#Use filter() to keep only the words whose length is less than k.
#Then use reduce() to find largest word among them.
#print None if no word qualifies

from functools import reduce

n = int(input("enter the number of words:"))
k = int(input("enter value of k:"))

l = []
for i in range(n):
    word = input("enter the word:")
    l.append(word)

lfilter = list(filter(lambda x:len(x)<k,l))
print("The filtered list is:",lfilter)

if len(lfilter) == 0:
    print("None")
else:
    longest_word = reduce(lambda x,y:x if len(x)>len(y) else y,lfilter)
    print("The longest word is:",longest_word)


