s="   hello world  "
#Checking the length of string
a = len(s)
print(a)

#Changing Case
print(s.upper())
print(s.lower())
print(s.title())
print(s.capitalize())

#Removing Whitespaces
print(s,s.lstrip(),sep="\n") 
#Removes whitespaces and newlines from the left of string
print(s,s.rstrip(),sep="\n") 
#Removes whitespaces and newlines from the right of string
print(s,s.strip(),sep="\n") 
#Removes the whitespaces and newlines from the both sides of string

#Finding and Replacing
st="Python is a very interesting and interesting language."
print(st.find("is")) #Output:7 i.e. find("is",0,len(st))
#find(substring,start,stop) it returns the index of the first occurence is it is available in the given range otherwise returns -1
print(st.replace("interesting","awesome")) 
#Replaces all the occurences of the gievn substring with the provided substring

#Splitting and Joining
txt="Apples,Bananas,Oranges"
print(txt.split(",")) 
#By default the string is splitted at a whitespace
print(",".join(['Apples', 'Bananas', 'Oranges']))
#It is used to join each element of a string or a list with the provided character.

#Checking String Properties
txt=""
print(txt.isupper())
#Returns True if whole string is uppercase otherwise False 
print(txt.islower())
#Returns True if whole string is lowercase otherwise False 
print(txt.isalpha())
#Returns True if the string only contains alphabets otherwise False even if the whitespace or special character is present
print(txt.isspace())
#Returns True if the string only contains whitespaces otherwise False
print(txt.isalnum())
#Returns True if the string contains alphabets or digits or both otherwise False even if the whitespace or special character is present
print(txt.isdigit())
#Returns True if the string contains digits(0-9) otherwise False even if the string has whitespaces or special characters

#ord and chr functions
print(ord("A")) #Returns ASCII value of given character
print(chr(65))  #Returns the Alphabet represented by the given ASCII value