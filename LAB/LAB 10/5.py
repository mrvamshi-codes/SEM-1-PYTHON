# A closure is a function that remembers the values from the place
# where it was created, even after that place has finished running.
# Write a function make_running_average() that returns another function.
# Every time this returned function is called with a new value,
# it should return the running average of all the values seen so far.
# Do not use any global variable — store the total and count using
# closure state (variables in the outer function, changed using nonlocal).
# Print the running average after each of n values is added,
# rounded to 2 decimal places.

# Sample Input:

def make_running_average():
    total = 0
    count = 0
    def inner(new_value):
        nonlocal total , count
        total+= new_value
        count+=1
        return total/count
    return inner

n = int(input())
values = list(map(int,input().split()))

a = make_running_average()
print(a(10))
print(a(20))
print(a(30))
print(a(40))

#output 
'''
4
10 20 30 40
10.0
15.0
20.0
25.0
'''