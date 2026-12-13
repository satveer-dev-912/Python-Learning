def sum(a,b):
    c=a+b #Local Variable that exists as long as the function executes and is detroyed when the function ends and can be accessed within a function only
    z=1 #It creates a local variable called z that exists until function returns a value
    return c
z=10 #Global Variable it can be accessed throughout the whole program it can be accessed anywhere in the program
print(z)
print(sum(3,5))
x=10 #Global Variable
def fun():
    global x #Global keyword modifies the global variable inside a function
    x=5 #Local Variable
    return x

print(fun())
print(x)