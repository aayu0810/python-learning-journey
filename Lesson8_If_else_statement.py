""" -The indentation is really important in nested if - else loop
    - The reason of putting And operator first in the loop is because
    -if both are true then first statement will print
    -if either is true then second and third condition will print
    -if neither is true then last statement will print
     """


is_male = True
is_tall = True

if is_male and is_tall:
  print("Your are a Tall Male")

elif is_male:
    print("Your are a Male")

elif is_tall:
    print("Your are Tall")

else :
    print("Your are a Male or Tall or both")

