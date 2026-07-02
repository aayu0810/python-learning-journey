# working with lists in python

friends = ["richa","sakshi", "srija", "mandy"]
print(friends)

print (friends [1])
print (friends [2:3])
print (friends [:2])
print (friends [-2])
friends [2]= "Bharti"
print (friends)

print(len(friends))
print (friends[0]+"\n" +friends[1]+"\n" +friends[2]+"\n"+friends[3]+"\n")
# to have the list appear in vertical format

# now let's study functions in lists
#let's start with extend function to add one list into the other list

family = ["mota", "akku", "mumma","papa"]
friends.extend(family)
print (friends)

#or else if we want to concatenate two lists and make a new list
family_friends=friends + family

print (family_friends)

# now let's check how to add items to the lists
# two ways - insert() and append()
#insert() used to insert an item in a specific index
# append() used to just add items , no specific index

family.insert(3, "veera dii")
family.append("priyanka dii")

print (family)


#similar to add items to a list , there are 2 ways to delete items from a list
# one is remove()-doesn't use indexing
# second is pop()- use indexing - if indexing not mentioned then deletes the last item from the list
# del keyword is used to delete the whole list  and also to delete a specific items just like pop
# clear() method is used to clear a list and return an empty

family.remove("priyanka dii")
print (family_friends)

family.pop (1)
print (family)

del family_friends
family.clear()

print (family)
