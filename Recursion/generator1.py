#Generator function
def generator_func():
    yield 1
    yield 2
    yield 3

#code to check the generator function
'''for value in generator_func():
    print(value)'''

# A function containing yield becomes a generator function.
# yield produces a value and pauses execution.
# Execution resumes when the next value is requested.
# Calling a generator function creates a generator object.




#executing the same generator function using next()
obj = generator_func()
print(next(obj)) #1
print(next(obj)) #2
print(next(obj)) #3

# next() retrieves one value at a time from the generator.
# Each call resumes execution from the previous yield.