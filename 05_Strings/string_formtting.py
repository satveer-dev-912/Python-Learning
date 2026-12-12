#String Formatting
txt="Dear {}, you are awarded a prize of ${}."
a="Sumit"
a1=100000
b="Suresh"
b1=1200
c="Anika"
c1=2000
s1=txt.format(a,a1)
print(s1)
s2=txt.format(b,b1)
print(s2)
s3=txt.format(c,c1)
print(s3)


#f-string
a="Sumit"
a1=100000
b="Suresh"
b1=1200
c="Anika"
c1=2000
print(f"Dear {a}, you are awarded a prize of ${a1}.")
print(f"Dear {b}, you are awarded a prize of ${b1}.")
print(f"Dear {c}, you are awarded a prize of ${c1}.")

print("{name} is chosen as the representative of {club} club.".format(name="Satveer",club="Sports"))

x=5
y=10
print(f"The sum of {x} and {y} is: {x+y}")

pi=3.14159
print(f"Pi rounded to 2 decimal places is : {pi:.2f}")


#Padding and Alignment
s="Python"
print(f"{s:>10}") #Right Align
print(f"{s:<10}") #Left Align
print(f"{s:^10}") #Centre Align