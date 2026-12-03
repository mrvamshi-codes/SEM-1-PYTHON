#You are given n x-coordinates and n y-coordinates. 
#Form points using zip(). Using max() and min()
#(with a key function based on |x| and |y|),
#find the point farthest from the origin and the point closest to the origin.

n = int(input())
X = list(map(int,input().split()))
Y = list(map(int,input().split()))

points = list(zip(X,Y))

far = max(points , key = lambda p:abs(p[0])+abs(p[1]))
near = min(points , key = lambda p:abs(p[0])+abs(p[1]))
print("Point farthest from origin:",far)
print("Point closest to origin:",near)

#input 
'''3
1 4 2
1 -4 3'''
#output
#Point farthest from origin: (4, -4)
#Point closest to origin: (1, 1)