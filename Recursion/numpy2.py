import numpy as np


b = np.array([[1,2,3],[4,7,6]])

print("dim of b",b.ndim)     #dim of b 2   (ndim -- no. of dimensions)
print("shape of b",b.shape)  # shape of b (2,3)  (shape -- size of each dimension)
print("size",b.size)         #size 6             (total elements)
print("datatype",b.dtype)    #datatype int64

#BASIC OPERATIONS

c = np.array([1,2,3])
d = np.array([4,5,6])
#
print("addition")
print(c+d)
#
print("multiplication")
print(c*d)
#
print("sorting")
sorted_arr = np.sort(b)
print(sorted_arr)
#
print("concatenation")
print(np.concatenate((c,d)))   #(c,d) is a tuple
#
print("Reshaping")
z = np.array([1,2,3,4,5,6])
print(z.reshape(2,3))

#
print("Indexing and slicinig of (1D Arrays)")
arr = np.arange(10)
print(arr[5])
print(arr[2:8])
#
print("indexing (2D arrays)")
matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(matrix[2,2])
#9  (row3,column3)
#
print("Boolean indexing")
data = np.array([10,20,30,40,50])
print(data[data<25])
#10,20