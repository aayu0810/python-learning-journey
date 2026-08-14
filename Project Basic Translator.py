"""
We're gonna build a basic translator where
for every letter a ,a symbol @ would replace it and for
every l , a symbol ! would replace it , also for every letter o
a number 0 will replace it ,these are few tricks that
are used by hackers to send out phising emails
and the sender domain letters are replaced with symbols like these
for example : Paypal- P@ypa!
"""


phrase = input ("Please enter a phrase : ")
translation = ""

for letter in phrase:
        if letter == "a":
            translation = translation + "@"

        elif letter == "l":
            translation = translation + "!"

        elif letter == "o":
            translation = translation + "0"

        else:
            translation = translation + letter
print (translation)



