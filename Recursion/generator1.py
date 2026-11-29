#Generator function
def generator_func():
    yield 1
    yield 2
    yield 3

#code to check the generator function
for value in generator_func():
    print(value)