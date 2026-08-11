
# Guess a word three times, if guess right you win, otherwise you lost.

SecretWord = " Wish"
guess= ""

guess_counter = 0
guessLimit= 3


while guess!= SecretWord and guess_counter < guessLimit :
  guess = input(" Guess the word: ")
  guess_counter += 1

if guess == SecretWord:
 print ("Congratulations, you won !!")

else:
 print (" you're out of guesses")








