# define a function with def keyword
#indentation is generally required in functions
# afunction usually have two parts , definition and calling of functions
# let's create a function to say Hii to the user

def Say_Hello():
    user_name = input("Enter your name: ")
    print("Hello "+ user_name)

print("Bonjour")
Say_Hello()       #function is being called here
print("Have a good day")

""" Rule for naming a function- 1) should start with a letter or underscore
                                2) should contain only numbers , letters and underscores
                                3) function names are always case sensitive"""

# return statement is used when we want an output from the function

#let's create a function for finding and returning  a cube of a number
def cube(x):
    return x*x*x

Number= int(input("Enter a number: ")) # asking the user for the number they want the cube calculated for

print((f'cube of {Number} is: {cube(Number)}' )) # function is called, f string is used to concatenate the integer into string