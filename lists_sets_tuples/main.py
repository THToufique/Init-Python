# collection = single "variable" used to store multiple values
# List = [] ordered and changeable. Duplicates OK
# Set = {} unordered and immutable, but Add/Remove OK. No duplicates
# Tuples = () ordered and unchangeable. Duplicates OK, FASTER

# fruits = ["apple", "orange", "banana", "coconut"]

#print(dir(fruits))
#rint(len(fruits))
#print(fruits[0])

# for fruit in fruits:
#     print(fruit)

#print("apple" in fruits)

# fruits[0] = "pineapple"
# for fruit in fruits:
#     print(fruit)

# fruits.append("pineapple")
# print(fruits)
# fruits.remove("apple")
# print(fruits)
# fruits.insert(1, "guava")
# print(fruits)
# fruits.sort()
# print(fruits)
# fruits.reverse()
# print(fruits)

# if need to reverse alphabatically
# fruits.sort()
# fruits.reverse()
# print(fruits)
# fruits.clear()
# print(fruits)
# print(fruits.index("coconut"))
# print(fruits.count("banana"))

# Set
# Sets are unordered for that reason it can not show index values

# fruits = {"apple", "orange", "banana", "coconut"}
# print(fruits)
# fruit = fruits.add("pineapple")
# fruits.remove("apple")
# fruits.pop()
# fruits.clear()
# print(fruits)

# Tuples
fruits = ("apple", "orange", "banana", "coconut")

print(fruits.count("coconut"))

for fruit in fruits:
    print(fruit)

# NOTE 1:
# A Collection is a single variable
# used to store multiple values.

# Common collection types in Python:
# List   -> []
# Set    -> {}
# Tuple  -> ()

# NOTE 2:
# List:
# - Ordered
# - Changeable (Mutable)
# - Allows duplicates

# Example:
# fruits = ["apple", "banana", "apple"]

# NOTE 3:
# List indexes start from 0.

# Example:
# fruits[0]

# accesses the first element.

# NOTE 4:
# for loops can iterate through collections.

# Example:
# for fruit in fruits:
#     print(fruit)

# NOTE 5:
# "in" checks whether a value exists
# inside a collection.

# Example:
# "apple" in fruits

# Returns:
# True or False

# NOTE 6:
# Lists are mutable,
# meaning values can be changed.

# Example:
# fruits[0] = "pineapple"

# NOTE 7:
# Common List Methods:

# append()
# Adds an item at the end.

# Example:
# fruits.append("mango")

# NOTE 8:
# remove()
# Removes a specific item.

# Example:
# fruits.remove("apple")

# NOTE 9:
# insert(index, value)
# Inserts an item at a specific position.

# Example:
# fruits.insert(1, "guava")

# NOTE 10:
# sort()
# Sorts the list alphabetically or numerically.

# Example:
# fruits.sort()

# NOTE 11:
# reverse()
# Reverses the order of the list.

# Example:
# fruits.reverse()

# NOTE 12:
# To reverse alphabetically:

# fruits.sort()
# fruits.reverse()

# First sort alphabetically,
# then reverse the sorted list.

# NOTE 13:
# clear()
# Removes all items from the list.

# Example:
# fruits.clear()

# NOTE 14:
# index()
# Returns the index position of an item.

# Example:
# fruits.index("coconut")

# NOTE 15:
# count()
# Counts how many times an item appears.

# Example:
# fruits.count("banana")

# NOTE 16:
# Set:
# - Unordered
# - Immutable items
# - No duplicates allowed
# - Add/Remove operations allowed

# Example:
# fruits = {"apple", "banana"}

# NOTE 17:
# Since sets are unordered,
# they do not support indexing.

# Example:
# fruits[0]

# This will cause an error.

# NOTE 18:
# Common Set Methods:

# add()
# Adds an item.

# remove()
# Removes an item.

# pop()
# Removes a random item.

# clear()
# Removes all items.

# NOTE 19:
# Tuples:
# - Ordered
# - Unchangeable (Immutable)
# - Allows duplicates
# - Faster than lists

# Example:
# fruits = ("apple", "banana")

# NOTE 20:
# Since tuples are immutable,
# values cannot be changed after creation.

# Example:
# fruits[0] = "mango"

# This will cause an error.

# NOTE 21:
# Tuples support methods like:
# count()
# index()

# Example:
# fruits.count("coconut")

# Counts how many times "coconut" appears.

# NOTE 22:
# In this program:

# fruits = ("apple", "orange", "banana", "coconut")

# for fruit in fruits:
#     print(fruit)

# prints each fruit one by one.

# NOTE 23:
# dir(collection)
# shows all available methods
# for that collection type.

# Example:
# print(dir(fruits))

# NOTE 24:
# len(collection)
# returns the total number of items.

# Example:
# len(fruits)

# Output:
# 4