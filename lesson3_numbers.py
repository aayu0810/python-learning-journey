#let's start working with numbers now
#it's really easy to deal with numbers in python

print (2)
print(2.75)
print(-234)
print (3+4)
print(12/3)

# for complex calculations we can still do it

print (3*4+5)
print(3*(4+5))
print(10%5)
#storing numbers inside variables

Num = 3*(4+5)

# printing number with strings we use f strings

MyNum = f'{Num} is my favourite number'
print(MyNum)

# Let's go with some in built functions in numbers in python

NewNum = (pow(3,4))   #power function 3^4
print(NewNum)

LowestNum=(min(4,6))    #minimum number amongst the two numbers
print(LowestNum)

BiggestNum=(max(4,6))   #maximum number amongst the two numbers
print(BiggestNum)

WholeNum=(round(1.23345))  #round of a number
print(WholeNum)

# we can also find out the type of number using type()
print(type(WholeNum))

