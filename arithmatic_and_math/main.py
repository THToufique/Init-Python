#friends = 10

#friends = friends + 1
#friends += 1 # Augmented Assignment Operators
# friends = friends - 1
# friends -= 1
# friends = friends * 3
# friends *= 3
# friends = friends / 2
# friends /= 2
# friends = friends ** 2
# friends **= 2
# remainder = friends % 3
# friends %= 3
# print(f"You have {friends} friends")

## Math related functions
# x = 3.14
# y = -4
# z = 5

# result = round(x)
# print(result)

# result1 = abs(y)
# print(result1)

# result2 = pow(4, 3)
# print(result2)

# result3 = max(x, y, z)
# print(result3)

# result4 = min(x, y, z)
# print(result4)

import math

x = 9.9

# print(math.pi)
# print(math.e)
# result = math.sqrt(x)
# result = math.ceil(x)
result = math.floor(x)
print(result)

# Summary:
# NOTE 1:
# Augmented Assignment Operators are shortcut operators
# used to update the value of a variable.

# Examples:
# x += 1   -> x = x + 1
# x -= 1   -> x = x - 1
# x *= 2   -> x = x * 2
# x /= 2   -> x = x / 2
# x **= 2  -> x = x ** 2
# x %= 3   -> x = x % 3

# NOTE 2:
# The "%" operator is called the Modulus Operator.
# It returns the remainder after division.
# Example:
# 10 % 3
# Output: 1

# NOTE 3:
# round() rounds a number to the nearest integer.
# Example:
# round(3.14)
# Output: 3

# NOTE 4:
# abs() returns the absolute (positive) value of a number.
# Example:
# abs(-4)
# Output: 4

# NOTE 5:
# pow(base, exponent) raises a number to a power.
# Example:
# pow(4, 3)
# Output: 64

# NOTE 6:
# max() returns the largest value among given numbers.
# Example:
# max(3, 7, 2)
# Output: 7

# NOTE 7:
# min() returns the smallest value among given numbers.
# Example:
# min(3, 7, 2)
# Output: 2

# NOTE 8:
# The math module provides additional mathematical functions.
# To use it:
# import math

# NOTE 9:
# math.pi gives the value of π (pi).
# Example:
# math.pi
# Output: 3.141592653589793

# NOTE 10:
# math.e gives the value of Euler's number (e).
# Example:
# math.e
# Output: 2.718281828...

# NOTE 11:
# math.sqrt(x) returns the square root of a number.
# Example:
# math.sqrt(9)
# Output: 3.0

# NOTE 12:
# math.ceil(x) rounds a number UP to the nearest integer.
# Example:
# math.ceil(9.1)
# Output: 10

# NOTE 13:
# math.floor(x) rounds a number DOWN to the nearest integer.
# Example:
# math.floor(9.9)
# Output: 9

# NOTE 14:
# To use functions like sqrt(), ceil(), and floor(),
# you must import the math module first.