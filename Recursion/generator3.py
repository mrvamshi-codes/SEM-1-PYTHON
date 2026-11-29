#Generator numbers -- fibonacci numbers
def fibonacci(nums):
    x,y = 0,1
    for i in range(nums):
        x,y = y,x+y
        yield x 


# Generator function - square
def square(nums):
    for i in nums:
        yield i**2

# Pipelining connects multiple generators
# to perform a series of operations.

print(sum(square(fibonacci(7))))
# The output of one generator becomes
# the input of another generator.
