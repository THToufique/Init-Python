name = input("Enter your full name: ")
phone_number = input("Enter you phone number: ")

result = len(name)
print(result)

result1 = name.find("o")
result2 = name.rfind("o")
result3 = name.rfind("y")
name = name.capitalize()
name1 = name.upper()
name2 = name.lower()
name3 = name.isdigit()
name4 = name.isalpha()
dash_count = phone_number.count("-")
phone_number1 = phone_number.replace("-", " ")

print(result1)
print(result2)
print(result3)
print(name)
print(name1)
print(name2)
print(name3)
print(name4)
print(dash_count)
print(phone_number1)
print(help(str))

# NOTE 1:
# len() returns the total number of characters
# in a string.

# Example:
# name = "Python"
# len(name)
# Output: 6

# NOTE 2:
# find() searches for the first occurrence
# of a character or substring in a string.

# Example:
# name.find("o")

# If found:
# Returns the index position.

# If not found:
# Returns -1

# NOTE 3:
# rfind() means "reverse find".
# It searches from right to left
# and returns the last occurrence.

# Example:
# name.rfind("o")

# NOTE 4:
# String indexes start from 0.

# Example:
# "Python"
#  P  y  t  h  o  n
#  0  1  2  3  4  5

# NOTE 5:
# capitalize() makes the first character uppercase
# and the remaining characters lowercase.

# Example:
# "python".capitalize()
# Output: "Python"

# NOTE 6:
# upper() converts all characters to uppercase.

# Example:
# "Python".upper()
# Output: "PYTHON"

# NOTE 7:
# lower() converts all characters to lowercase.

# Example:
# "Python".lower()
# Output: "python"

# NOTE 8:
# isdigit() checks whether a string
# contains only digits (0-9).

# Example:
# "123".isdigit() -> True
# "12a".isdigit() -> False

# NOTE 9:
# isalpha() checks whether a string
# contains only alphabet letters.

# Example:
# "Python".isalpha() -> True
# "Python123".isalpha() -> False

# NOTE 10:
# count() counts how many times
# a character or substring appears.

# Example:
# phone_number.count("-")

# NOTE 11:
# replace() replaces characters or substrings
# with another value.

# Example:
# phone_number.replace("-", " ")

# Meaning:
# Replace "-" with a space.

# NOTE 12:
# Strings are immutable in Python.
# This means original strings cannot be changed directly.
# Most string methods return a new modified string.

# Example:
# name.upper()
# returns a new string instead of modifying original.

# NOTE 13:
# help(str) displays all available methods
# and information related to Python strings.

# It is useful for learning built-in string functions.

# NOTE 14:
# Input taken using input() is always stored
# as a String by default.

# Example:
# phone_number = input("Enter number: ")

# NOTE 15:
# In this program:
# name.find("o") finds the first "o"
# name.rfind("o") finds the last "o"
# name.rfind("y") searches for "y"

# If "y" does not exist,
# the output will be -1.