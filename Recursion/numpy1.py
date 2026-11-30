import numpy as np 

#print(np.zeros((3,3)))
'''[[0. 0. 0.]
 [0. 0. 0.]
 [0. 0. 0.]]'''
#print(np.ones((3,3)))
'''[[1. 1. 1.]
 [1. 1. 1.]
 [1. 1. 1.]]'''

a = np.array([1,2,3])
print(a)

b = np.array([[1,2,3],[4,7,6]])
print(b,type(b))
#<class 'numpy.ndarray'>



i = b[1,2]
print(i)    #6

print(np.arange(10))     #[0 1 2 3 4 5 6 7 8 9]
