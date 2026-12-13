def sum(a,b):
    print("Hey I am summing")
    c=a+b
    global z #This will refer to global variable z and not create a local variable z
    z=0
    return c
z=10
print(sum(4,5))
print(z)