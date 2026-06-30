"""  Getting started to know some built-in functions to modify and concatenate strings
"""
phrase = "Giraffe Academy"

print(phrase.upper())
print(phrase.islower())
print(len(phrase))
print (phrase[0])
print (phrase[1:3])
print (phrase.index("a"))
print (phrase.replace("Giraffe", "aayushya").upper())
print(phrase.split(" "))
print(phrase.count("a"))

"now let's start with concatenation of strings, for which we would take a new variable phrase2"

phrase2= "cancel culture"
TotalPhrase= phrase+" "+phrase2.upper()
print(TotalPhrase)

"using f strings to concatenate strings with numbers"

price = 65
amount= f'the price is {price}'
print(amount)

"""this is where we concatenated string with number using f string , but,
   what if we want to concatenate the string with a variable and then a string with a number ,
   therefore, once we have started the f string everything inside the f string quotes is treated 
   as a string because of that we can't concatenate the variable (phrase) in that string because 
   it'll be treated a string not a variable that contains string, that is why we used two f tsrings"""

totalPrice= (f'The fees for  '+ phrase +f' is {price} dollars')
print(totalPrice)

" we can also perform math operation inside the f strings"

Aayu = (phrase.replace("Giraffe Academy", "Aayushya's Academy"))


AnnualPrice= (f'The annual charge for joining the '+ Aayu+ f' is {65*6} dollars.')
print(AnnualPrice)