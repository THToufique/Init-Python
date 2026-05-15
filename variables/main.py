# Variable: A container for a value (string, integer, float, boolean)
#           A variable behaves as if it was the value it contains

# Strings
first_name = "TH"
last_name = "Toufique"
food_name = "Pizza"
email = "testmail1234@gmail.com"

print(f"Hello {first_name}{last_name}")
print(f"Your favourite food is {food_name}")
print(f"You email address is: {email}")


# Integers
age = 25
quantity = 3
num_of_students = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students")

# Floats
price = 10.99
gpa = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"Your gpa is {gpa}")
print(f"You ran {distance}km")

# Boolean

is_students = True
for_sale = True
is_online = True


print(f"Are you a student?: {is_students}")

# Example:
if is_students:
    print("You are a student")
else:
    print("You are not a student")

if for_sale:
    print("That item is for sale!")
else:
    print("That item is NOT available")

if is_online:
    print("You are online")
else:
    print("You are offline")


# Summary:
# NOTE 1:
# The "f" before a string means "formatted string".
# It lets you insert variables or expressions inside {} brackets.
# Example:
# name = "TH"
# print(f"Hello {name}")

# NOTE 2:
# A String is a data type used to store text or characters.
# Example: "Hello", "Python", "Pizza"

# NOTE 3:
# An Integer (int) is a whole number without decimals.
# Example: 1, 25, 100, -7

# NOTE 4:
# A Float is a number that contains decimal points.
# Example: 3.14, 10.99, 5.5

# NOTE 5:
# A Boolean is a data type that has only two values:
# True or False.
# It is mainly used for conditions and decision making in programs.

# NOTE 6:
# Variables are containers used to store data values.
# Example:
# age = 25
# Here, "age" is the variable and 25 is the value stored in it.

# NOTE 7:
# Booleans are usually used internally in programs
# for checking conditions, not mainly for displaying
# True/False or 1/0 directly to users.
# Example:
# if is_online:
#     print("User is online")