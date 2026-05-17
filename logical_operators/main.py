# Logical operators = evaluate multiple conditions (or, and, not)
#                   or = at least one condition must be True
#                   and = both conditions must be True
#                   not = inverts the condition (not False, not True)

# or operator example:
# temp = 25
# is_raining = True

# if temp > 35 or temp < 0 or is_raining:
#     print("The outdoor event is cancelled")
# else:
#     print("The outdoor event is still scheduled")

# and operator example:
temp = 20
is_sunny = False

if temp >= 28 and is_sunny:
    print("It is hot outside!")
    print("It is sunny!")
elif temp <= 0 and is_sunny:
    print("It is cold outside!")
    print("It is sunny!")
elif 28 > temp > 0 and is_sunny:
    print("It is warm outside!")
    print("It is sunny!")

# not operator example:
elif temp >= 28 and not is_sunny:
    print("It is hot outside!")
    print("It is cloudy!")
elif temp <= 0 and not is_sunny:
    print("It is cold outside!")
    print("It is cloudy!")
elif 28 > temp > 0 and not is_sunny:
    print("It is warm outside!")
    print("It is cloudy!")

# NOTE 1:
# Logical operators are used to combine multiple conditions.

# Main logical operators:
# or
# and
# not

# NOTE 2:
# The "or" operator returns True
# if at least one condition is True.

# Example:
# True or False  -> True
# False or False -> False

# Example in code:
# if temp > 35 or temp < 0:
#     print("Extreme weather")

# NOTE 3:
# The "and" operator returns True
# only if BOTH conditions are True.

# Example:
# True and True   -> True
# True and False  -> False

# Example in code:
# if temp >= 28 and is_sunny:
#     print("It is hot and sunny")

# NOTE 4:
# The "not" operator reverses a Boolean value.

# Examples:
# not True  -> False
# not False -> True

# Example in code:
# if not is_sunny:
#     print("It is cloudy")

# NOTE 5:
# Boolean variables store only two values:
# True or False.

# Example:
# is_sunny = False

# NOTE 6:
# Conditions can contain multiple comparisons together.

# Example:
# temp >= 28 and is_sunny

# Meaning:
# Temperature must be 28 or more
# AND it must also be sunny.

# NOTE 7:
# Python allows chained comparisons.

# Example:
# 28 > temp > 0

# Meaning:
# temp is less than 28
# AND greater than 0 at the same time.

# Equivalent to:
# temp < 28 and temp > 0

# NOTE 8:
# The program checks conditions from top to bottom.
# When one condition becomes True,
# the remaining elif conditions are skipped.

# NOTE 9:
# "elif" is used to check multiple conditions one after another.

# Example:
# if condition1:
#     code
# elif condition2:
#     code
# else:
#     code

# NOTE 10:
# Indentation is important in Python.
# All code inside if, elif, and else blocks
# must be properly indented.

# NOTE 11:
# In this program:
# temp = 20
# is_sunny = False

# The condition:
# 28 > temp > 0 and not is_sunny

# becomes:
# True and True

# So the output will be:
# It is warm outside!
# It is cloudy!