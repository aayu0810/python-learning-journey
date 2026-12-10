
# Day 1 - Python Fundamentals
# Exercise 1: Linear Search

numbers = [12, 45, 23, 67, 89, 34]
target = 67
found = False

for number in numbers:
    if number == target:
        found = True
        break

if found:
    print("Number found")
else:
    print("Number not found")
