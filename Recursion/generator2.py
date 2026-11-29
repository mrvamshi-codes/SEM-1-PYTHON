# Generator expressions create generator objects
# without explicitly using def and yield.

# List comprehension
#a = [i**2 for i in range(5)]

# Generator expression
#b = (i**2 for i in range(5))

# Unlike list comprehension, values are generated
# only when required instead of storing them all at once.

generator_exp = (i**3 for i in range(11) if i%2!=0)

for value in generator_exp:
    print(value)