def increment_result(f):
    def inner(*args):
        result = f(*args)
        return result + 1
    return inner

@increment_result
def multiply(a,b):
    return a*b

a,b = map(int,input().split())
print(multiply(a,b))

#output 
'''
3 4
13'''