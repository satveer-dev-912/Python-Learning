#There are Two types of modules in Python:
#1.Built in Modules
import math
print(math.sqrt(25))
import os

#2.External Modules
import mymodule  #Creating your own module
print(mymodule.Hello())
print(mymodule.sum(2,3))

import requests
r=requests.get("https://www.google.com")
print(r.text)
