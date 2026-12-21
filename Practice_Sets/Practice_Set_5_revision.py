#=======================================================================
#=======================================================================
#SECTION 1:Variables , Data Types & Basic Output
#=======================================================================
#=======================================================================
#Q1.. Create variables to store your name, age, height, and whether you are a student. Print each value and its data type.
'''name="Salman Khan"
print("Name =",name)
print(type(name))
age=60
print("Age =",age)
print(type(age))
height=1.75
print("Height =",height)
print(type(height))
student=True
print("Are you a Student?",student)
print(type(student))
'''

#Q2. Create integer, float, string, and Boolean variables. Use type() to display each data type.
'''name="Salman Khan"
print(type(name))
age=60
print(type(age))
height=1.75
print(type(height))
student=True
print(type(student))
'''

#Q3.Assign a value to a variable, update it twice, and print the value after each update.
'''a=12
a+=67
print(a)
a-=89
print(a)
'''

#Q4. Store the price of an item and its quantity in variables. Calculate and display the total cost.
'''price=float(input("Enter the price of a CD Player:"))
qty=int(input("Enter the quantity of Cd Player:"))
print("Total Price =",price*qty)
'''

#Q5. Swap the values of two variables using a temporary third variable.
'''a=int(input("Enter the value of a: "))
b=int(input("Enter the value of b: "))
print("Value of a before swapping: ",a)
print("Value of b before swapping: ",b)
c=a
a=b
b=c
print("Value of a after swapping: ",a)
print("Value of b after swapping: ",b)
'''

#Q6.Swap the values of two variables without using a temporary variable.
'''a=int(input("Enter the value of a: "))
b=int(input("Enter the value of b: "))
print("Value of a before swapping: ",a)
print("Value of b before swapping: ",b)
a=a+b
b=a-b
a=a-b
print("Value of a after swapping: ",a)
print("Value of b after swapping: ",b)
'''

#Q7. Predict the output and explain the type of each result: 7 / 2, 7 // 2, 7 % 2, 2 ** 3.
'''print(7/2) #Output:3.5 <class 'float'>
print(type(7/2))
print(7//2) #Output:3 <class 'int'>
print(type(7//2))
print(7%2) #Output:1 <class 'int'>
print(type(7%2))
print(2**3) #Output:8 <class 'int'>
print(type(2**3))
'''

#Q8.Write a program that prints a three-line introduction using separate print() calls.
'''print("I am MS Dhoni")
print("I am a former Indian Cricker and the winner of 2011 World Cup")
print("I retired from all the formats in 2019")
'''

#Q9. Use a single print() call with sep and end to display three words separated by | on one line.
#print("Apple","Orange","Mango",sep="|",end=" ")

#Q10. Print a sentence containing a quotation mark, a backslash, and text on separate lines using escape sequences.
#print("This is my first \"Python Programme\"\nI aspire to become an AI\\ML Engineer.")

#Q11.Add comments to a short program explaining what each important line does.
'''n=int(input("Enter a number:")) #Takes an integer value as an input
fact=1 #Intializes fact variable to 1 to find the factorial
for i in range(n,1,-1): #for loop is used to calculate the factorial
    fact=fact*i #fact variable is updated
print("Factorial of",n,"is:",fact) #Factorial is printed
'''

#Q12.Create two variables with the same value and print their types and values.
'''a=12
print(type(a))
print(a)
A=12
print(type(A))
print(A)
'''
#===================================================================
#===================================================================
#SECTION 2:Input,Output & Type Casting
#===================================================================
#===================================================================
#Q13.Ask the user for their name and print a personalized welcome message.
'''name=input("Enter your name please:")
print(f"Hey {name}!,Welcome to the Visual Studio Code!!!")
'''

#Q14. Ask the user for two numbers, convert them to integers, and display their sum, difference, product, and quotient.
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
print("Sum of",a,"and",b,"is:",a+b)
print("Difference of",a,"and",b,"is:",a-b)
print("Product of",a,"and",b,"is:",a*b)
print("Quotient =",a/b)
'''

#Q15.Take a decimal number as input, convert it to an integer, and display both values. Explain what changed.
'''a=float(input("Enter a float value:"))
print(a)
a=int(a)
print(a)#Decimal value was printed as it is before typecasting and after converting it to integer type the decimal places were removed and only the integer value was printed 
'''

#Q16. Take a number as input and display its square and cube.
'''n=int(input("Enter a number:"))
print("Square of",n,"is:",n**2)
print("Cube of",n,"is:",n**3)
'''

#Q17. Ask for a user's birth year and calculate their approximate age using the current year entered by the user.
'''byr=int(input("Enter your birth year:"))
cyr=int(input("Enter the current year:"))
print("Your age is:",cyr-byr)
'''

#Q18.Ask for a price and quantity, convert both inputs to suitable numeric types, and calculate the bill.
'''price=float(input("Enter the price:"))
qty=int(input("Enter the quantity:"))
print("Total Price =",price*qty)
'''

#Q19. Take a temperature in Celsius as input and convert it to Fahrenheit.
#F=(C*9)/5+32
'''C=int(input("Enter the temperature in Degree Celcius:"))
print("Temperature in Fahrenheit:",(C*9)/5+32)
'''

#Q20. Ask for marks in three subjects and display the total and average.
'''m=int(input("Enter the marks in Mathematics:"))
p=int(input("Enter the marks in Physics:"))
c=int(input("Enter the marks in Chemistry:"))
print("Total Marks =",(m+p+c))
print("Average Marks =",(m+p+c)/3)
'''

#Q21.Take a string containing digits, convert it to an integer, and add 25 to it.
'''n=input("Enter a number:")
n=int(n)
print(n+25)
'''

#Q22.Ask for a user's first and last name separately and print their full name with a space between them.
'''fname=input("Enter your First Name:")
lname=input("Enter your Last Name:")
print(f"{fname} {lname}")
'''
#=================================================================
#=================================================================
#SECTION 3:Operators & Precedence
#=================================================================
#=================================================================
#Q23. Use arithmetic operators (+, -, *, /, //, %, **) on two user-entered numbers and display every result.
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
print("a+b=",a+b)
print("a-b=",a-b)
print("a*b=",a*b)
print("a/b=",a/b)
print("a//b=",a//b)
print("a%b =",a%b)
print("a**b=",a**b)
'''
#Q24.Use comparison operators to compare two numbers and print the result of each comparison.(>,<,==,>=,<=,!=)
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
print(a>b)
print(a<b)
print(a==b)
print(a>=b)
print(a<=b)
print(a!=b)
'''

#Q25. Use and, or, and not to test whether a person meets two eligibility conditions of your choice.
'''m=int(input("Enter the marks in Mathematics:"))
p=int(input("Enter the marks in Physics:"))
c=int(input("Enter the marks in Chemostry:"))
t=(m+p+c)
if(t>=90):
    print("Grade A")
elif(t>=70 and t<90):
    print("Grade B")
elif(t>=50 and t<70):
    print("Grade C")
elif(t>=30 and t<50):
    print("Grade D")
elif(t==30):
    print("Grade E")
elif(t<30 and t>=27):
    print("Re-test")
else:
    print("Fail")
'''
#Q26.Demonstrate +=, -=, *=, /=, //=, %=, and **= on a variable. Print the value after each update.
'''a=int(input("Enter a number:"))
a+=12
print(a)
a-=89
print(a)
a*=23
print(a)
a/=7
print(a)
a//=67
print(a)
a%=2
print(a)
a**=4
print(a)
'''
#Q27. Check whether a given character or word exists inside a user-entered string using the in operator.
'''s=input("Enter a random string:")
print("is" in s)
'''

#Q28.Demonstrate not in with a word that is absent from a sentence.
'''s=input("Enter a random string:")
print("are" not in s)
'''

#Q29.Compare two variables using == and is. Explain why equality and identity are different concepts.
'''a=12
b=12
print(a==b) #It compares the actual values stored in the variable
print(a is b) #It compares the object in memory or in simple words it compares the memory address of variables(id(a)==id(b))
'''

#Q30. Predict the result of a compound expression containing +, *, **, //, and parentheses. Then verify it in Python.
'''x=(4 + 2) * 3 ** 2 // 5
# (6)*3**2//5
# 6*9//5
# 54//5
# 10
print(x)
'''

#Q31. Build a simple two-number calculator using arithmetic operators.
'''a=int(input("Enter first number:"))
b=int(input("Enter the second number:"))
ch=int(input("Press 1 for Addition\nPress 2 For Subtraction\nPress 3 for Multiplication\nPress 4 for Division\nPress 5 for Exponentiation\nPress 6 for Modulus\nPress 7 for Floor Division\n-->"))
match(ch):
    case 1:
        print("Addition =",a+b)
    case 2:
        print("Subtraction =",a-b)
    case 3:
        print("Multiplication =",a*b)
    case 4:
        print("Division =",a/b)
    case 5:
        print("Exponentiation =",a**b)
    case 6:
        print("Modulus =",a%b)
    case 7:
        print("Floor Division =",a//b)
    case _:
        print("Wrong Choice!!")
'''

#Q32.Calculate a shopping bill after applying a percentage discount and then adding a percentage tax.
'''n=int(input("Enter the total MRP:"))
dis=float(input("Enter the percentage discount:"))
tax=float(input("Enter the percentage tax:"))
bill= n - (dis*n)/100 + (tax*n)/100
print("Final Bill =",bill)
'''
#================================================================
#================================================================
#SECTION 4:Conditional Statements
#================================================================
#================================================================
#Q33. Check whether an entered integer is positive, negative, or zero.
'''n=int(input("Enter a number:"))
if(n>0):
    print("Positive")
elif(n<0):
    print("Negative")
else:
    print("Zero")
'''

#Q34. Check whether a number is even or odd.
'''n=int(input("Enter a number:"))
if(n%2==0):
    print("It is an Even Number")
else:
    print("It is an Odd Number")
'''
#Q35.Find the greater of two numbers. Also handle the case where both are equal.
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
if(a>b):
    print(a,"is greater.")
elif(b>a):
    print(b,"is greater.")
else:
    print("Both the numbers are equal.")
'''
#Q36.Find the largest of three numbers using if/elif/else.
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
if(a>b and a>c):
    print("Largest number is:",a)
elif(b>a and b>c):
    print("Largest number is:",b)
else:
    print("Largest number is:",a)
'''
#Q37.Check whether a year is a leap year.
'''year=int(input("Enter the year:"))
if((year%400==0)or(year%100!=0 and year%4==0)):
    print("It is a Leap Year")
else:
    print("It is not a Leap Year")
'''
#Q38.Check whether a character entered by the user is a vowel or consonant. Handle uppercase input too.
'''ch=input("Enter a character:")
if(ch in "AEIOUaeiou"):
    print("It is a vowel")
else:
    print("It is a consonant")
'''
#Q39.Check whether a number is divisible by both 5 and 11.
'''n=int(input("Enter a number:"))
if(n%5==0 and n%11==0):
    print("The given number is divisible by both 5 and 11")
else:
    print("The given number is not divisible by both 5 and 11")
'''
#Q40.Convert marks into grades using a clearly defined set of grade ranges.
'''p=int(input("Enter the marks in Physics(out of 100):"))
c=int(input("Enter the marks in Chemistry(out of 100):"))
m=int(input("Enter the marks in Mathematics(out of 100):"))
t=(p+c+m)
p=t/3
if(p>=90):
    print("Grade A+")
elif(p>=80 and p<90):
    print("Grade A")
elif(p>=70 and p<80):
    print("Grade B")
elif(p>=60 and p<70):
    print("Grade C")
elif(p>=27 and p<60):
    print("Grade D")
else:
    print("Fail!!!")
'''

#Q41.Check voting eligibility using age. Display a suitable message for an ineligible user.
'''age=int(input("Enter your age:"))
if(age<18 and age>0):
    print("You are a minor, you are not eligible for voting.")
elif(age>=18):
    print("You are eligible to vote.")
'''
#Q42.Create a login check using nested if statements: first verify the username, then the password.
'''user_name="satveer-dev-912"
password="091224"
u=input("Enter the username:")
p=input("Enter the password")
if(u==user_name):
    print("Username Verified!!")
    if(p==password):
        print("Password Verified!!")
        print("Login Successfull!!")
'''
#Q43.Create a calculator that accepts two numbers and an operator (+, -, *, /). Handle division by zero and invalid operators.
'''a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
op=input("Enter the operator for the calculation that you want to perform\nAddition->\'+\'\nSubtraction->\'-\'\nDivision->\'/\'\nMultiplication->\'*\'\n-->")
match(op):
    case '+':
        print("Addition =",a+b)
    case '-':
        print("Subtraction =",a-b)
    case '*':
        print("Multiplication =",a*b)
    case '/':
        print("Division =",a/b)
    case _:
        print("Wrong Choice!!")
'''
#=================================================================
#=================================================================
#SECTION 5:Loops & Iterations
#=================================================================
#=================================================================
#Q44. Print the numbers from 1 to 50 using a for loop.
'''for i in range(1,51):
    print(i)
'''
#Q45. Print the numbers from 50 down to 1 using a loop.
'''for i in range(50,0,-1):
    print(i)
'''
#Q46.Print all even numbers between 1 and 100
'''for i in range(1,101):
    if(i%2==0):
        print(i)
'''
#Q47. Print all odd numbers between 1 and 100.
'''for i in range(1,101):
    if(i%2!=0):
        print(i)
'''
#Q48. Display the multiplication table of a number entered by the user.
'''n=int(input("Enter the number:"))
for i in range(1,11):
    print(n,"X",i,"=",n*i)
'''
#Q49. Find the sum of the first N natural numbers using a loop.
'''N=int(input("Enter the number of natural numbers to added:"))
sum=0
for i in range(1,N+1):
    sum+=i
print("The sum of first",N,"natural numbers is:",sum)
'''
#Q50. Find the factorial of a non-negative integer using a loop.
'''n=int(input("Enter a number:"))
fact=1
if(n==0):
    print("Factorial of given number is: 1")
elif(n>0):
    for i in range(n,1,-1):
        fact*=i
    print("Factorial of given number is:",fact)
else:
    print("Please enter a non-negative integer!!")
'''
#Q51. Count how many digits are present in a positive integer using a while loop.
'''n=int(input("Enter a positive integer:"))
count=0
while(n>=1):
    count+=1
    n=n//10
print("No. of Digits :",count)
'''
#Q52. Calculate the sum of the digits of an integer using a while loop.
'''n=int(input("Enter a positive integer:"))
temp=n
sum=0
while(temp>=1):
    sum+=temp%10
    temp//=10
print("Sum of Digits of",n,"is:",sum)
'''
#Q53.Reverse the digits of an integer using a loop, without converting it to a string.
'''n=int(input("Enter the number:"))
temp=n
rev=0
while(temp>=1):
    rev=(rev*10) + (temp%10)
    temp//=10
print("Reverse of",n,"is:",rev)
'''
#Q54. Check whether an integer is a palindrome using a loop.
'''n=int(input("Enter a number:"))
temp=n
rev=0
while(temp>=1):
    rev=(rev*10)+(temp%10)
    temp//=10
if(rev==n):
    print("It is a pallindrome.")
else:
    print("It is not a pallindrome.")
'''
#Q55 Check whether a number is prime. Handle values less than 2 correctly.
'''import math
n=int(input("Enter a number:"))
count=1
if(n==1):
    print("1 is neither Prime nor Composite.")
else:
    for i in range(2,int(math.sqrt(n))):
        if(n%i==0):
           count+=1
    if(count==1):
        print("It is a Prime Number.")
    else:
        print("It is not a Prime Number.")
'''
#Q56. Print all prime numbers between 1 and N.
'''import math
def prime(n):
    count=1
    for i in range(2,int(math.sqrt(n))+1):
        if(n%i==0):
            count+=1
    if(count==1):
        return n
    else:
        return f"{n} is not a prime number."
a=int(input("Enter the range:"))
for i in range(2,a+1):
    print(prime(i))
'''
#Q57. Generate the first N terms of the Fibonacci sequence using a loop.
'''x=0
y=1
z=0
n=int(input("Enter the number of terms to be printed in Fibonacci Series:"))
i=1
while(i<=n):
    print(z)
    x=y
    y=z
    z=x+y
    i+=1
'''
#Q58.Use break to stop a loop when the user enters a chosen sentinel value.
'''while True:
    n=int(input("Enter a sentinel value to terminate this Loop:"))
    if(n==1):
        print("The Loop is terminated, Thank You!!!")
        break
'''
#Q59. Use continue to skip multiples of 3 while printing numbers from 1 to 30.
'''for i in range(1,31):
    if(i%3==0):
        continue
    print(i) 
'''
#Q60.Use pass in a small example and explain what it does.
'''for i in range(1,11):
    if(i==8):
        pass #pass statement is used when we don't know at the time of writing the code what statement to be written so we use pass statement it just actsas a placeholder nothing else it is just a blank or empty statement.
    print(i)
'''
#Q61. (a)Use nested loops to print a right-angled star triangle.
#eg. *
#    * *
#    * * *
#    * * * *
#    * * * * *
'''n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
 for j in range(1,i+1):
  print("*", end=" ")
 print()
'''
#(b) eg.* * * * *
#       * * * *
#       * * *
#       * *
#       *
'''n=int(input("Enter the number of rows:"))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
'''
#(c)eg.* * * * *
#        * * * *
#          * * *
#            * *
#              *
'''n=int(input("Enter the number of rows:"))
for i in range(n):
    for j in range(i):
        print(" ",end=" ")
    for k in range(n-i):
        print("*",end=" ")
    print()
'''
#Q62. Use nested loops to print a centered pyramid pattern. 
#       *
#     * * *
#   * * * * *  
# * * * * * * *
'''n=int(input("Enter the number of rows:"))
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()
'''   
#Q63. Use nested loops to print a multiplication grid from 1 to 5.
'''for i in range(1,6):
    for j in range(1,6):
        print(i*j,"\t",end=" ")
    print()
'''
#Q64. Create a number-guessing loop with a fixed secret number and a limited number of attempts.
'''print("---Number Guessing Game---\n---Guess a number between 1 to 10---\n---One Person -> 3 Attempts!!!")
for i in range(3,0,-1):
    n=int(input("---Guess The Number---\n--> "))
    if(n==6):
        print("Yayy!!!, You won the game!!!!")
        break
    elif(n!=6):
        print("Try Again!!!\nAttempts Left -->",i-1)
'''
#=======================================================================
#=======================================================================
#SECTION 6:Strings: Operations, Indexing, Slicing & Methods
#=======================================================================
#=======================================================================
#Q65.Take a string and display its first character, last character, and middle character (handle even and odd lengths).
'''str1=input("Enter a string:")
print("Frist Character is:",end=" ")
print(str1[0])
print("Last Character is:",end=" ")
print(str1[-1])
print("Middle Character is:",end=" ")
print(str1[(0+len(str1)-1)//2])
'''
#Q66.Print every character of a string on a separate line using a loop.
'''s=input("Enter a string:")
for i in s:
    print(i)
'''
#Q67. Display a string in reverse using slicing, then reverse it again using a loop.
'''s=input("Enter a string:")
print(s[::-1])
for i in range(len(s)-1,-1,-1):
    print(s[i],end="")
'''
#Q68. Extract the first three characters, last three characters, and every second character using slicing.
'''s=input("Enter a String:")
print(s[0:3])
print(s[-3:])
print(s[::2])
'''
#69. Check whether a string is a palindrome. Ignore letter case.
'''s=input("Enter a string:")
if(s[::-1].lower()==s.lower()):
    print("String is a Pallindrome.")
else:
    print("String is not a Pallindrome.")
'''
#70. Count the number of vowels in a string using a loop.
'''s=input("Enter a string:")
c=0
for i in s:
    if(i.lower() in "aeiou"):
        c+=1
print("No. of Vowels in the given string are :",c)
'''
#Q71.Count vowels, consonants, digits, and spaces in a user-entered string.
'''s=input("Enter a string:")
v=0
c=0
d=0
sp=0
for i in s:
    if(i.lower() in "aeiou"):
        v+=1
    elif(i.lower() in "bcdfghjklmnpqrstvwxyz"):
        c+=1
    elif(i.isdigit()):
        d+=1
    elif(i.isspace()):
        sp+=1
print("No. of Vowels:",v,"\nNo. of Consonants:",c,"\nNo. of digits:",d,"\nNo. of Spaces:",sp)
'''
#Q72. Count how many times a chosen character occurs in a string, both with a method and with a loop.
#1.Using Loop:
'''s=input("Enter a string:")
ch=input("Enter a character:")
c=0
for i in s:
    if(i==ch):
        c+=1
print(ch,"occurs",c,"times in the given string.")
'''
#2.Using method or function:
'''s=input("Enter a string:")
ch=input("Enter a character:")
print(ch,"occurs",s.count(ch),"times in the given string.")
'''
#Q73. Remove leading and trailing spaces from a string using an appropriate string method.
'''s=input("Enter a string:")
print(s.strip())
print(s.lstrip())
print(s.rstrip())
'''
#Q74. Convert a sentence to uppercase, lowercase, and title case.
'''s=input("Enter a string:")
print(s.upper())
print(s.lower())
print(s.title())
'''
#Q75.Replace every occurrence of a chosen word in a sentence with another word.
'''s=input("Enter s string:")
word1=input("Enter the word to be replaced:")
word2=input("Enter the word to insert in place of replaced word:")
print(s.replace(word1,word2))
'''
#Q76.Split a sentence into words and join the words using hyphens.
'''s1=input("Enter s string:")
s2=s1.split()
print(s2)
print("-".join(s2))
'''
#Q77. Check whether a string starts with a chosen prefix and ends with a chosen suffix.
'''s=input("Enter a string:")
if(s.startswith("The") and s.endswith("Bhola.")):
    print(True)
'''
#Q78. Find the index of a substring. Handle the case where the substring is not found.
'''s=input("Enter a string:")
print(s.find("is")) #If substring is not found then -1 is returned.
'''
#Q79. Count the number of words in a sentence. Consider multiple spaces between words.
'''s=input("Enter a string:")
print("No. of words in the given string:",len(s.split()))
'''
#80. Build a new string containing only the alphabetic characters from the input.
'''s1=input("Enter a string:")
s2=""
for i in s1:
    if(i.isalpha()):
        s2=s2+i
print(s2)
'''
#Q81.Find the longest word in a sentence without using a list or other data structure; process the split words directly.
'''s1=input("Enter a string:")
s2=""
for i in s1.split():
    if(len(i)>len(s2)):
        s2=i
print("The longest word in the string is:",s2)
'''
#Q82.Check whether two strings are anagrams using string operations and loops, without using dictionaries or sets.
'''s1=input("Enter first string:")
s2=input("Enter second string:")
l1=list(s1)
l1.sort()
l2=list(s2)
l2.sort()
if(l1==l2):
    print("The given strings are anagram.")
else:
    print("The given strings are not anagram.")
'''
#Q83. Create a username cleaner: remove outer spaces, convert to lowercase, and replace internal spaces with underscores.
'''user=input("Enter a username:")
s1=user.strip()
s2=s1.lower()
s3="_".join(s2.split())
print("The cleaned Username is:",s3)
'''
#Q84. Explore immutability: attempt to change one character of a string by index, observe the error, and create a corrected string instead.
'''s=input("Enter a string:")
s[0]="S" # An error will occur because the strings are immutable.
'''
# String Formatting, f-Strings & format()
#Q85.Print a user's name and age using an f-string.
'''name="Michael Jackson"
age=18
print(f"Name:{name}\nAge:{age}")
'''
#Q86. Display two numbers and their sum in one neatly formatted f-string.
'''a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print(f"Sum of {a} and {b} is : {a+b}")
'''
#Q87. Format a price to exactly two digits after the decimal point using an f-string.
'''price=float(input("Enter a price:"))
print(f"Price correct upto two decimal places is : {price:.2f}")
'''
#Q88.Use an f-string expression to display the square of a number without creating a separate result variable.
'''x=int(input("Enter a number:"))
print(f"Square of {x} is : {x*x}")
'''
#Q89. Display a percentage with a % sign using an f-string.
'''p=int(input("Enter the marks in Physics:"))
c=int(input("Enter the marks in Chemistry:"))
m=int(input("Enter the marks in Mathematics:"))
per=(p+c+m)/3
print(f"Percentage is : {per}%")
'''
#90.Create a three-line student report using f-strings, with aligned labels and values.
'''name="John Jakes"
age=18
per=94.4
print(f"---Student Report---\nName of Student :{name}\nAge :{age}\nPercentage :{per}")
'''
#91. Use the format() method with positional placeholders to insert a name and age.
'''name="John Jakes"
age=18
print("Name of Student :{}\nAge :{}".format(name,age))
'''
#Q92.Use named placeholders with format() to insert a person's name, city, and course.
#print("Name :{name}\nCity :{city}\nCourse :{course}".format(name="John Jakes",city="Kanpur",course="BCA"))

#Q93. Format a decimal number to two places using format().
'''pi=3.142857
print("Value of pi upto two decimal places is :",format(pi, ".2f"))
'''
#=========================================================================
#=========================================================================
#SECTION 7:Functions: Definition, Arguments, Return & Reuse
#=========================================================================
#=========================================================================
#Q95. Define a function greet() that prints a greeting. Call it three times.
'''def greet():
    print("Hello!!, Welcome to Python Programming.")
greet()
greet()
greet()
'''
#Q96. Define greet_user(name) that accepts a name and prints a personalized greeting.
'''def greet(s):
    print(f"Hello {s}!!, Welcome to Python Programming.")
name=["John Jakes","Michael Jackson","Mathew Hayden"]
for i in name:
    greet(i)
'''
#Q97.Create add(a, b), subtract(a, b), multiply(a, b), and divide(a, b) functions.
'''def add(a,b):
    print(f"Sum of {a} and {b} is :{a+b}")
def subtract(a,b):
    print(f"Difference of {a} and {b} is :{a-b}")
def multiply(a,b):
    print(f"Product of {a} and {b} is :{a*b}")
def divide(a,b):
    print(f"Division of {a} and {b} is :{a/b}")
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
add(x,y)
subtract(x,y)
multiply(x,y)
divide(x,y)
'''
#Q98.Create a function that accepts a number and prints whether it is even or odd.
'''def even_odd(n):
    if(n%2==0):
        print("It is an Even Number.")
    else:
        print("It is an Odd number.")
n=int(input("Enter a number:"))
even_odd(n)
'''
#Q99. Create a function that returns the square of a number. Store the returned value and print it outside the function.
'''def square(x):
    return x**2
n=int(input("Enter a number:"))
sqr=square(n)
print("Square of",n,"is :",sqr)
'''
#Q100.Write two versions of a function: one that prints a result and one that returns it. Explain the difference.
#1.Function that prints a result:
'''def sum(a,b):
    print(f"Sum of {a} and {b} is :{a+b}")
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
sum(x,y)
'''
#2.Function that returns a value:
'''def sum(a,b):
    return a+b
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
sum1=sum(x,y)
print(f"Sum of {x} and {y} is :{sum1}")
'''
#Q101. Create a function that returns the largest of three numbers.
'''def largest(a,b,c):
    if(a>=b and a>=c):
        print("Largest number is :",a)
    elif(b>=a and b>=c):
        print("Largest number is :",b)
    else:
        print("Largest number is :",c)
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
z=int(input("Enter third number:"))
largest(x,y,z)
'''
#Q102. Create a function that calculates simple interest from principal, rate, and time.
'''def SI(p,r,t):
    print("Simple Interest is :",(p*r*t)/100)
p=float(input("Enter the Principle Amount:"))
r=float(input("Enter the Rate of Interest:"))
t=int(input("Enter the Time in years:"))
SI(p,r,t)
'''
#Q103. Create a function that returns the factorial of a number using a loop.
'''def fact(n):
    fact1=1
    for i in range(n,1,-1):
        fact1=fact1*i
    print(f"Factorial of {n} is :{fact1}")
n=int(input("Enter the number:"))
fact(n)
'''
#Q104. Create a function that returns the sum of digits of an integer.
'''def sum_of_digits(n):
    sum=0
    temp=n
    while(temp>=1):
        sum+=(temp%10)
        temp//=10
    print(f"Sum of digits of {n} is :{sum}")
x=int(input("Enter a number:"))
sum_of_digits(x)
'''
#Q105.Create a function that checks whether a number is prime and returns True or False.
'''import math
def check_prime(n):
    count=1
    for i in range(2,int(math.sqrt(n))+1):
        if(n%i==0):
            count+=1
    if(count==1):
        return True
    else:
        return False
x=int(input("Enter a number:"))
print("If the Number is Prime-->True\nIf the Number is not Prime-->False")
print(check_prime(x))
'''
#Q106. Create a function that converts Celsius to Fahrenheit and returns the result.
'''def C_to_F(c):
    return (c*9)/5+32
C=float(input("Enter the Temperature in Degree Celcius:"))
F=C_to_F(C)
print(f"{C} degree Celcius = {F} degree Fahrenheit.")
'''
#Q107.Create a function with a default parameter for a greeting message.
'''def greet(name="Alice"):#Default Parameter
    print(f"Hello {name}!!, Welcome to Python Programming.")
s=input("Enter your name:")
greet()
greet(s)'''
#Q108.Call a function using positional arguments, then call it using keyword arguments.
'''def largest(a,b,c):
    if(a>=b and a>=c):
        print("Largest number is :",a)
    elif(b>=a and b>=c):
        print("Largest number is :",b)
    else:
        print("Largest number is :",c)
# x=int(input("Enter first number:"))
# y=int(input("Enter second number:"))
# z=int(input("Enter third number:"))
largest(10,20,30) #Positional Arguments
largest(b=78,a=9,c=34) #Keyword Arguments
'''
#Q109. Create a function with required parameters and one default parameter. Call it correctly in multiple ways.
'''def SI(p,r,t=5):
    print("Simple Interest is :",(p*r*t)/100)
SI(10000,5)
SI(10000,5,3)
SI(r=6,p=10000,t=9)
'''
#Q110.Create a function that accepts a number and a power, with the power defaulting to 2.
'''def pow(n,p=2):
    print(n**p)
x=int(input("Enter a number:"))
power=int(input("Enter the power:"))
pow(x)
pow(x,power)
'''
#Q111. Create a menu-driven calculator by separating each operation into its own function.
'''a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
ch=int(input("Press 1 for addition\nPress 2 for Subtraction\nPress 3 for Multiplication\nPress 4 for Division\nPress 5 for Modulus\nPress 6 for Exponentiation\nPress 7 for Floor Division\n-->"))
def add(x,y):
    print(f"Sum of {x} and {y} is :{x+y}")
def subtract(x,y):
    print(f"Difference of {x} and {y} is :{x-y}")
def multiply(x,y):
    print(f"Product of {x} and {y} is :{x*y}")
def divide(x,y):
    print(f"Division of {x} and {y} is :{x/y}")
def modulus(x,y):
    print(f"Modulus of {x} and {y} is :{x%y}")
def pow(x,y):
    print(f"Exponentiation of {x} and {y} is :{x**y}")
def floor(x,y):
    print(f"Floor Division of {x} and {y} is :{x//y}")
match(ch):
    case 1:
        add(a,b)
    case 2:
        subtract(a,b)
    case 3:
        multiply(a,b)
    case 4:
        divide(a,b)
    case 5:
        modulus(a,b)
    case 6:
        pow(a,b)
    case 7:
        floor(a,b)
    case _:
        print("Wrong Choice !!")
'''
#Q112. Write a function that validates marks are between 0 and 100 before returning a grade.
'''def marks(n):
    if(n>=0 and n<=100):
        print("Marks Validated!!!")
x=int(input("Enter your marks:"))
marks(x)
'''
#==============================================================================
#==============================================================================
#SECTION 8:Lambda Functions 
#==============================================================================
#==============================================================================
#Q113. Create a lambda function that returns the square of a number. 
'''n=int(input("Enter a number:"))
square=lambda x:x**2
print("Square of",n,"is :",square(n)) 
'''
#Q114. Create a lambda function that accepts two numbers and returns their product. 
'''a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
product=lambda x,y:x*y
print(f"Product of {a} and {b} is :{product(a,b)}")
'''
#Q115. Create a lambda function that returns the larger of two numbers. 
'''x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
larger=lambda a,b:a if(a>b) else b
print(larger(x,y),"is Larger number.")
'''
#Q116. Use a lambda expression with a conditional expression to return 'Even' or 'Odd'. 
'''n=int(input("Enter a number:"))
even_odd=lambda x:"Even" if(x%2==0) else "Odd"
print(n,"is an",even_odd(n),"number.")
'''
#Q117. Create a lambda function that converts Celsius to Fahrenheit. 
'''C_to_F=lambda c:(c*9)/5+32
C=float(input("Enter the Temperature in Degree Celcius:"))
print(C,"degree Celcius =",C_to_F(C),"degree Fahrenheit")
'''
#Q118. Create a lambda function that returns the length of a string. 
'''length=lambda s:len(s)
s=input("Enter a string:")
print("Length of the given string is :",length(s))
'''
#Q119. Write the same simple operation once using def and once using lambda. Compare the two forms.
#1.
'''def square(n):
    return n**2
x=int(input("Enter a number:"))
print("Square of",x,"is :",square(x))
'''
#2.
'''square=lambda x:x**2
n=int(input("Enter a number:"))
print("Square of",n,"is :",square(n))
'''
#=============================================================================
#=============================================================================
#SECTION 9:Recursion 
#=============================================================================
#=============================================================================
#Q120. Write a recursive function that prints numbers from 1 to N.
#def num(n):
'''def num(n):
    if(n==0):
        return None
    num(n-1)
    print(n)
x=int(input("Enter a number:"))
num(x)'''
    
#Q121. Write a recursive function that prints numbers from N down to 1. 
'''def num(n):
    if(n==0):
        return None
    print(n)
    return num(n-1)
x=int(input("Enter a number:"))
num(x)
'''
#Q122. Calculate factorial using recursion. Identify the base case and recursive case. 
'''def fact(n):
    if(n==1):
        return 1
    return n*fact(n-1)
x=int(input("Enter a number:"))
print("Factorial of",x,"is :",fact(x))
'''
#Q123. Calculate the sum of numbers from 1 to N using recursion. 
'''def sum(n):
    if(n==0):
        return 0
    return n + sum(n-1)
x=int(input("Enter a number:"))
print("Sum of numbers from 1 to",x,"is :",sum(x))
'''
#Q124. Find the Nth Fibonacci number using recursion for a small N. 
'''def fib(n):
    if(n==0 or n==1):
        return n
    return fib(n-2) + fib(n-1)
n=int(input("Enter the nth term of Fibonacci Series:"))
print(f"{n}th term of Fibonacci Series is :{fib(n)}")
'''
#Q125. Find the sum of digits of a number using recursion. 
'''def sum_of_digits(n):
    if(n==0):
        return 0
    return (n%10) + sum_of_digits(n//10)
x=int(input("Enter a number:"))
print("Sum of digits of",x,"is :",sum_of_digits(x)) 
'''
#Q126. Reverse the digits of a number using recursion or explain the extra state your design needs.
'''def reverse(n,rev=0):
    if(n==0):
        return rev
    rev=(rev*10)+(n%10)
    return reverse(n//10,rev)
x=int(input("Enter a number:"))
print(reverse(x))
'''
#Q127. Write a recursive function to calculate a number raised to a non-negative integer power. 
'''def pow(n,p):
    if(p==0):
        return 1
    return n*pow(n,p-1)
x=int(input("Enter a number:"))
y=int(input("Enter power:"))
print(pow(x,y))
'''
#Q128.Write a recursive function to print the Fibonacci Series upto N terms.
'''def Fib(n):
    if(n==0 or n==1):
        return n
    return Fib(n-2) + Fib(n-1)
n=int(input("Enter the Number of Terms in Fibonacci Series:"))
for i in range(n):
    print(Fib(i))
'''