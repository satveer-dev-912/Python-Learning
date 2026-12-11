#If-Else Conditional Statements
#Q1.
n=int(input("Enter an integer:"))
if(n>0):
    print("Positive")
elif(n<0):
    print("Negative")
else:
    print("Zero")

#Q2.
age=int(input("Enter your age:"))
if(age>=18):
    print("Person is eligible to vote")
else:
    print("Person is not eligible to vote")

#Q3.
n=int(input("Enter a number:"))
if(n%2==0):
    print("Even")
else:
    print("Odd")

#Match-Case Statements
#Q1.
n=int(input("Enter the number of day (1-7):"))
match(n):
    case 1:
        print("Monday")
    case 2:
        print("Tuesday:")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")

#Q2.
n1=int(input("Enter the first number:"))
n2=int(input("Enter the second number:"))
o=int(input("Press 1 for Addition\nPress 2 for Subtraction\nPress 3 for Multiplication\nPress 4 for Division\nPress 5 for Floor Division\nPress 6 for Exponentitation\nPress7 for Modulus:"))
match(o):
    case 1:
        print("Addition =",n1+n2)
    case 2:
        print("Subtraction =",n1-n2)
    case 3:
        print("Multiplication =",n1*n2)
    case 4:
        print("Divsion =",n1/n2)
    case 5:
        print("Floor Division =",n1//n2)
    case 6:
        print("Exponentiation =",n1**n2)
    case 7:
        print("Modulus ",n1%n2)
    case _:
        print("Wrong Choice!!!")


#FOR Loops
#Q1.
for i in range(1,11):
    print(i)


#Q2.
n=int(input("Enter a number whose table you want to print:"))
for i in range(1,11):
    print(n,"X",i,"=",n*i)

#Q3.
sum=0
for i in range(1,101):
    sum+=i
print("Sum of all numbers from 1 to 100 is:",sum)

#Q4.
for i in range(1,5):
    for j in range(1,i+1):
        print("*",end=" ")
    print()

#WHILE Loops
#Q1.
i=1
while(i<=10):
    print(i)
    i+=1


#Q2.
a="091224"
while True:
    n=input("Enter the correct 6-digit password:")
    if(n==a):
        print("Password verified successfully!!!!")
        break

#Q3.
n=int(input("Enter a number:"))
rev=0
while(n>=1):
    rev=(rev*10)+(n%10)
    n=n//10
print("Reverse =",rev)

#Break,Continue & Pass Statements
#Q1.
for i in range(1,11):
    if(i==7):
        break
    print(i)


#Q2.
for i in range(1,11):
    if(i==5):
        continue
    print(i)


#Q3.
for i in range(1,6):
    if(i==3):
        pass