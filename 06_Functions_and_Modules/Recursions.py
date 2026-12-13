#Recursion is a concept in which a function calls itself
#Fibonacci Series:0 1 1 2 3 5 8 13....
#                :0 1 2 3 4 5 6 7....
#fib(0)=0
#fib(1)=1
#fib(2)=fib(0) + fib(1)
#fib(3)=fib(1) + fib(2)
#fib(4)=fib(2) + fib(3)
#fib(n)=fib(n-2) + fib(n-1)

def fib(n):
    #Base Case Condition
    if(n==0 or n==1):
        return n
    return fib(n-2) + fib(n-1) #Function Calling itself
print(fib(6))

'''fib(6)
fib(4) + fib(5)
fib(2) + fib(3) + fib(3) + fib(4)
fib(0) + fib(1) + fib(1) + fib(2) + fib(1) + fib(2) + fib(2) + fib(3)
0 + 1 + 1 + fib(0) + fib(1) + 1 + fib(0) + fib(1) + fib(0) + fib(1) + fib(1) + fib(2)
0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + fib(0) + fib(1)
0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + 0 + 1
'''

def fact(n):
    #Base Condition
    if(n==1):
        return 1
    return n*fact(n-1) #Function Calling itself

print(fact(5))

'''fact(5)
5*fact(4)
5*4*fact(3)
5*4*3*fact(2)
5*4*3*2*fact(1)
5*4*3*2*1=120
'''
