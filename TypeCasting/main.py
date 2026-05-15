# Typecasting - The process of converting a variable from one data type to another, str(), int(), float(), bool()

name = "THToufique"
age  = 25
gpa = 3.2
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

#Typecasting
print(f"Before typecasting - {gpa}")
gpa = int(gpa)
print(f"After typecasting - {gpa}")

print(f"Before typecasting - {age}")
age = float(age)
print(f"After typecasting - {age}")

# Typecasting and String Concatenation
age = str(age)
print(f"After typecasting: {age}")
print(f"Data type verification: ", type(age))

# ERROR: Trying to do and integer or float addition with String
#age += 1
#print(f"It will throw and error: {age}")
# The error:     age += 1
# TypeError: can only concatenate str (not "int") to str
# String concatanation with String will work
age += "1"
print(f"Concatanating string with string: {age}")
#OUTPUT: Concatanating string with string: 25.01 as we have typecasted age to float which was integer and then we have typecasted to string then added 1 so it became 25.01 else if we comment out the float typecasting the result would be: 251

name = bool(name)
print(name) # Result will be True if the name is empty string then it will be False

# Summary:
# NOTE 1:
# Typecasting means converting one data type into another.
# Python provides built-in functions for this:
# str()   -> Converts to String
# int()   -> Converts to Integer
# float() -> Converts to Float
# bool()  -> Converts to Boolean

# NOTE 2:
# The type() function is used to check the data type of a variable.
# Example:
# age = 25
# print(type(age))
# Output: <class 'int'>

# NOTE 3:
# Converting a float into an integer removes the decimal part.
# Example:
# gpa = 3.2
# int(gpa)
# Output: 3

# NOTE 4:
# Converting an integer into a float adds a decimal point.
# Example:
# age = 25
# float(age)
# Output: 25.0

# NOTE 5:
# Converting numbers into strings allows string operations
# like concatenation.
# Example:
# age = str(age)

# NOTE 6:
# You cannot add an integer directly with a string.
# Example:
# age = "25"
# age += 1
# This will cause a TypeError.

# NOTE 7:
# String + String performs concatenation.
# Example:
# "25" + "1"
# Output: "251"

# NOTE 8:
# Since age was converted to float first (25.0)
# and then converted to string ("25.0"),
# adding "1" results in:
# "25.01"

# NOTE 9:
# The bool() function converts values into True or False.

# Rules:
# Non-empty strings  -> True
# Empty strings      -> False
# Non-zero numbers   -> True
# Zero               -> False

# Example:
# bool("Hello") -> True
# bool("")      -> False

# NOTE 10:
# Boolean values are commonly used in conditions
# and decision-making statements like if-else.