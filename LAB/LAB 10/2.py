#You are given two lists A and B of n integers each. Pair up the elements using zip().
#Using max() and min() (with a key function based on product of each pair)
#find the pair with the maximum product and the pair with the minimum product.

n = int(input("enter the number of elements:"))
A = []
for i in range(n):
    element = int(input("enter the element for list A:"))
    A.append(element)   

B = []
for i in range(n):
    element = int(input("enter the element for list B:"))
    B.append(element)

merged_list = list(zip(A,B))
print(merged_list)

maximum = max(merged_list , key=lambda i: i[0]*i[1])
minimum = min(merged_list , key=lambda i: i[0]*i[1])
print("Pair with maximum product:", maximum)
print("Pair with minimum product:", minimum)
