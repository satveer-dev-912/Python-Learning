def add(a,b):
    x=a+b
    return x

z=add(3,6) #Positional Arguments
print(z)

def add1(a,b,c=3): #Default Arguments always follow right to left priority
    y=a+b+c
    return y
z1=add1(3,5)
print(z1)

def add2(a,b,c):
    x=a+b+c
    return x
z2=add2(c=9,a=8,b=7) #Keyword Arguments
print(z2)

def student(name,age):
    print(f"Name of Student:{name}\nAge of Student:{age}")
student(age=18,name="Pawan Shukla") #Keyword Arguments

def greet(name="John Jakes"):#Default Arguments
    return f"Hello!{name}"
s=greet()
print(s)

