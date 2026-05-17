# conditional expression = A one-line shortcut for the if-else statement(ternary-operator),
# Print or assign one of two values based on a condition
# X if condition else Y

num = 6
a = 6
b = 7
age = 25
temp = 30
user_role = "admin"
#print("Positive" if num > 0 else "Negative")

# result = "Even" if num % 2 == 0 else "ODD"
# print(result)

max_num = a if a > b else b
min_num = a if a < b else b
print(max_num)
print(min_num)

status = "Adult" if age >= 18 else "Child"
print(status)

weather = "Hot" if temp > 20 else "Cold"
print(weather)

access_level = "Full Access" if user_role == "admin" else "Limited Access"
print(access_level)

# NOTE 1:
# A Conditional Expression is a one-line shortcut
# for an if-else statement.
# It is also called a Ternary Operator.

# Syntax:
# value_if_true if condition else value_if_false

# NOTE 2:
# The condition is checked first.

# If the condition is True:
# Python returns the value before "if"

# If the condition is False:
# Python returns the value after "else"

# NOTE 3:
# Example:
# print("Positive" if num > 0 else "Negative")

# Meaning:
# If num is greater than 0,
# print "Positive"
# otherwise print "Negative"

# NOTE 4:
# Conditional expressions can be used
# to assign values to variables.

# Example:
# result = "Even" if num % 2 == 0 else "Odd"

# NOTE 5:
# "%" is the modulus operator.
# It returns the remainder after division.

# Example:
# 6 % 2 -> 0

# Since remainder is 0,
# the number is Even.

# NOTE 6:
# Conditional expressions are useful
# for writing short and clean code.

# Normal if-else:
# if age >= 18:
#     status = "Adult"
# else:
#     status = "Child"

# Short version:
# status = "Adult" if age >= 18 else "Child"

# NOTE 7:
# Example:
# max_num = a if a > b else b

# Meaning:
# If a is greater than b,
# max_num = a
# otherwise max_num = b

# NOTE 8:
# Example:
# min_num = a if a < b else b

# Meaning:
# It stores the smaller value
# between a and b.

# NOTE 9:
# String comparison can also be used
# in conditional expressions.

# Example:
# access_level = "Full Access" if user_role == "admin" else "Limited Access"

# Meaning:
# If the user role is "admin",
# give full access,
# otherwise limited access.

# NOTE 10:
# Conditional expressions improve readability
# when handling simple conditions in one line.

# NOTE 11:
# For complex conditions or multiple statements,
# normal if-elif-else blocks are usually better.