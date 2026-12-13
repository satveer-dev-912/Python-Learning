#Defining Functions
#Q1.
'''def greet():
    print("Hello, Python Learner!")
greet()
'''
#Q2.
'''def square(num):
    return num**2
print(square(26))
print(square(657))
print(square(19))
'''

#Function Arguments and Return Values
#Q1.
'''def full_name(first,last):
    return f"{first} {last}"
f="Michael"
l="Jakson"
print(full_name(f,l))
'''
#Q2.
'''def calculate_area(length, width=10):
    return length*width
print("Area of Rectangle =",calculate_area(12,3))
print("Area of Rectangle =",calculate_area(12))
'''

#Lambda Function
#Q1.
'''sum = lambda x,y:x+y
print(sum(34,56))
print(sum(3,4))
'''

#Q2.
'''list1=[1,2,3,4,5]
square= lambda x:x**2
print(list(map(square,list1))) #map() function applies a specified function to every item of a list or tuple
'''

#Recursion in Python
#Q1.
'''def factorial(n):
    if(n==1):
        return 1
    return n*factorial(n-1)
print(factorial(5))
print(factorial(6))
print(factorial(7))
'''

#Q2.
'''def sum_of_digits(n):
    if(n==0):
        return 0
    return (n%10) + sum_of_digits(n//10)
print(f"Sum of Digits of 1123 is:{sum_of_digits(1123)}")
'''

#Modules and Pip-Using External Libraries
#Q1.
'''import math
print(math.sqrt(144))
print(math.sin(math.radians(90)))
'''
#Q2.
'''import requests
r= requests.get("https://api.github.com")
print(r.json())
'''

#Variable Scope and Docstrings
#Q1.
'''def increment():
    counter=0
    return counter+1
print(increment())
print(increment())
print(increment())
print(increment())
'''
#Q2.
"""def multiply(a , b):
    '''
    This function returns the product of two numbers.
    
    Parameters:
    a(int):The first number.'
    b(int):The second number.
    
    Returns:
    c(int):Product of two numbers'''
    c=a*b
    return c
print(multiply.__doc__)
print(multiply(12,67))
"""

#Bonus Challenges
#Q1.
'''def fibonacci(n,a=0,b=1):
    if(n<=0):
        return 
    print(a,end=" ")
    fibonacci(n-1,b,a+b)
(fibonacci(8))
'''

#Q2.
'''def safe_divide(a ,b):
    if(b!=0):
        return a/b
    else:
        return "Cannot be divided by zero."
print(safe_divide(12,3))
print(safe_divide(12,0))
'''
#Q3.
'''import my_utils
print(my_utils.iseven(6))
print(my_utils.iseven(7))
print(my_utils.iseven(9))
'''
