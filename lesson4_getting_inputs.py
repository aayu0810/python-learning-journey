# Getting inputs from the user using Input() function

Name = input ("enter your name: " ) # input is used to get input from user and store it in variable name
Age = input ("enter your age: " )
print("hello " + Name + f' your {Age} years old')

# getting numbers as input () and performing match operations on it using built in module called math
# so first we're gonna import math module on the top of the file and use squareroot fucntion

import math

x = input ("Enter a number: ")
y= math.sqrt(int(x))

print (f" the square root of {x} is {y}")

