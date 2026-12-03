#You are given a list of n integers. Use filter() to pick out the numbers that are multiples of 3 .
# Then use reduce() to find their sum and their product.
# If there are no multiples of 3 print -1 -1

from functools import reduce

n = int(input("enter the number of elements:"))
l = []
for i in range(n):
    element = int(input("enter the element:"))
    l.append(element)

print("The original list is:",l)

lfilter = list(filter(lambda x:x%3==0,l))
print("The filtered list is:",lfilter)

if len(lfilter) == 0:
    print("-1 -1")
else:
    lreduce1 = (reduce(lambda x,y:x+y,lfilter,0))
    print("The sum of the filtered list is:",lreduce1)

    lreduce2 = (reduce(lambda x,y:x*y,lfilter,1))
    print("The product of the filtered list is:",lreduce2)


