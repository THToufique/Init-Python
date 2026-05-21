groceries = [["apples", "orange", "banana", "coconut"], 
             ["celery", "carrots", "potatoes"], 
             ["chicken", "fish", "turkey"]]

# print(groceries[0][1])
# print(groceries[0][1])

for collection in groceries:
    for food in collection:
        print(food, end=",")
    print()

# NOTE 1:
# A 2D Collection means a collection
# inside another collection.

# It is called "2D" because it works
# like rows and columns in a table.

# NOTE 2:
# In this program:
# groceries is a List containing
# multiple Lists.

# Example:
# groceries = [
#     ["apples", "orange", "banana", "coconut"],
#     ["celery", "carrots", "potatoes"],
#     ["chicken", "fish", "turkey"]
# ]

# NOTE 3:
# The outer list contains 3 inner lists.

# Row 0 -> Fruits
# Row 1 -> Vegetables
# Row 2 -> Meat items

# NOTE 4:
# Accessing elements in a 2D list
# requires two indexes.

# Syntax:
# collection[row][column]

# Example:
# groceries[0][1]

# Meaning:
# Row 0 -> ["apples", "orange", "banana", "coconut"]
# Column 1 -> "orange"

# Output:
# orange

# NOTE 5:
# Indexes start from 0.

# Example:
# groceries[0]

# accesses the first inner list.

# NOTE 6:
# Nested loops are commonly used
# with 2D collections.

# Outer loop:
# Iterates through rows.

# Inner loop:
# Iterates through items inside each row.

# NOTE 7:
# In this program:

# for collection in groceries:

# "collection" stores one inner list at a time.

# Example:
# ["apples", "orange", "banana", "coconut"]

# NOTE 8:
# The inner loop:

# for food in collection:

# iterates through each food item
# inside the current list.

# NOTE 9:
# end="," prevents print()
# from moving to a new line.

# Example:
# print(food, end=",")

# Output:
# apples,orange,banana,

# NOTE 10:
# print() without arguments
# creates a new line.

# It is used after the inner loop
# to move to the next row.

# NOTE 11:
# Output of this program:

# apples,orange,banana,coconut,
# celery,carrots,potatoes,
# chicken,fish,turkey,

# NOTE 12:
# 2D collections are useful for:
# - Tables
# - Matrices
# - Grids
# - Game boards
# - Storing grouped data

# NOTE 13:
# A 2D List is mutable,
# meaning values can be modified.

# Example:
# groceries[0][0] = "mango"

# NOTE 14:
# len(groceries)
# returns the number of rows.

# Example:
# len(groceries)

# Output:
# 3

# NOTE 15:
# len(groceries[0])
# returns the number of items
# in the first row.

# Output:
# 4

# NOTE 16:
# Each inner list can have
# different numbers of elements.

# Example:
# One row may contain 4 items,
# another may contain 3 items.