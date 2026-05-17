# while loop = execute some code WHILE come condition remains true

# Example 1:

# name = input("Enter your name: ")

# while name == "":
#     print("You did not enter your name!")
#     name = input("Enter your name: ")
# print(f"Hello {name}")


# Example 2:
# age = int(input("Enter your age: "))

# while age < 0:
#     print("Age can't be negetive!")
#     age = int(input("Enter your age: "))

# print(f"You are {age} years old!")

# Example 3:
# food = input("Enter a food you like (q to quit): ")

# while not food == "q":
#     print(f"You like {food}")
#     food = input("Enter another food you like (q to quit): ")

# print("Bye!")

# Example 4:

num = int(input("Enter a number between 1 - 10: "))
while num < 1 or num > 10:
    print(f"{num} is not valid!")
    num = int(input("Enter a number between 1 - 10: "))
print(f"Your number is {num}")

# NOTE 1:
# A while loop repeatedly executes code
# as long as a condition remains True.

# Syntax:
# while condition:
#     code

# NOTE 2:
# The condition is checked before each iteration.

# If the condition is True:
# The loop continues.

# If the condition becomes False:
# The loop stops.

# NOTE 3:
# Example:
# while name == "":
#     print("You did not enter your name!")

# Meaning:
# Keep asking for input
# while the name is empty.

# NOTE 4:
# A loop iteration means one complete execution
# of the loop body.

# NOTE 5:
# input() is commonly used with while loops
# for validation and repeated user input.

# NOTE 6:
# Example:
# while age < 0:

# Meaning:
# Repeat the loop
# while age is negative.

# This is called input validation.

# NOTE 7:
# The "not" operator reverses a condition.

# Example:
# not food == "q"

# Meaning:
# Continue the loop while food is NOT equal to "q".

# Equivalent to:
# food != "q"

# NOTE 8:
# "!=" means "not equal to".

# Example:
# if food != "q":
#     print("Continue")

# NOTE 9:
# In Example 3:
# Entering "q" stops the loop.

# This type of value is called a Sentinel Value,
# which is used to terminate a loop.

# NOTE 10:
# Logical operators can also be used
# inside while loop conditions.

# Example:
# while num < 1 or num > 10:

# Meaning:
# Continue looping if:
# num is less than 1
# OR
# num is greater than 10

# NOTE 11:
# The loop in Example 4 validates user input
# until the number is within the valid range.

# Valid range:
# 1 to 10

# NOTE 12:
# Be careful with while loops.
# If the condition never becomes False,
# the loop becomes an Infinite Loop.

# Example:
# while True:
#     print("This runs forever")

# NOTE 13:
# Proper indentation is required inside loops.

# Example:
# while condition:
#     print("Inside loop")

# NOTE 14:
# In Python, loops are very useful for:
# - Repeating tasks
# - Input validation
# - Menu systems
# - Games
# - Automation

# NOTE 15:
# In Example 4:
# If the user enters:
# 0 or 15

# The program prints:
# "<number> is not valid!"

# and keeps asking again
# until a valid number is entered.