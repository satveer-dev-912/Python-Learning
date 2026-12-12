#Basic String Operations
#Q1.
name="Michael Jackson"
print(name[0]) #First Character
print(name[-1]) #Last Character
print("Lenght of the string is:",len(name))


#Q2.
print(" ".join(["Hello","World"]))

#String Slicing and Indexing
#Q1.
text = "Python Programming"
print(text[0:6]) #First 6 characters
print(text[-6:]) #Last 6 characters
print(text[::2]) #Every second character

#Q2.
txt="Python Programming"
print(txt[::-1])

#String Methods and Functions
#Q1.
t=" i love python programming "
print(t.strip()) #Remove spaces from both the ends
print(t.title()) #Convert the text to title case
print(t.count("o")) #Count how many times 'o' appears 


#Q2.
x="abc123"
print(x.isalnum())

#String Formatting and f-strings

#Q1.
n="John"
a=25
s="My name is {} and I am {} years old."
print(s.format(n,a))

#Q2.
nme="John"
ag=25
print(f"My name is {nme} and I am {ag} years old.")


#String Manipulation Challenges
#Q1.
sentence="Coding in Python is fun."
print(sentence.replace("fun","awesome"))


#Q2.
sent="Coding in Python is fun."
print(sent.index("Python"))

#Q3.
sen="Coding in Python is fun."
(sen.upper())

#Bonus Questions
#Q1.
b=input("Enter a string:")
count=0
for i in b:
    if(i in "AEIOUaeiou"):
        count+=1
print("No. of vowels in the given string is :",count)

#Q2.
st=input("Enter a string:")
if(st==st[::-1]):
    print("Pallindrome")
else:
    print("Not Pallindrome")
