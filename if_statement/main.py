# if = Do some code only IF some condition is True else do something else

age = int(input("Enter your age: "))

if age >= 100:
    print("You are too old to sign up")
elif age < 0:
    print("You haven't been born yet!")
elif age >= 18:
    print("You are now signed up!")
else:
    print("You must be 18+ to sign up")

# NOTE 1:
# if statements are used to make decisions in a program.
# They execute code only if a condition is True.

# Syntax:
# if condition:
#     code

# NOTE 2:
# elif means "else if".
# It checks another condition if the previous condition was False.

# Syntax:
# elif condition:
#     code

# NOTE 3:
# else executes when all previous conditions are False.

# Syntax:
# else:
#     code

# NOTE 4:
# input() is used to take user input from the keyboard.
# Example:
# name = input("Enter your name: ")

# NOTE 5:
# input() always returns data as a String by default.
# That is why typecasting is needed when taking numbers.

# Example:
# age = int(input("Enter your age: "))

# NOTE 6:
# int() converts the input string into an Integer.
# Without int(), comparisons like >= or < with numbers
# may not work correctly.

# NOTE 7:
# Comparison operators are used to compare values.

# Examples:
# ==  Equal to
# !=  Not equal to
# >   Greater than
# <   Less than
# >=  Greater than or equal to
# <=  Less than or equal to

# NOTE 8:
# Conditions in if statements return Boolean values:
# True or False.

# Example:
# age >= 18
# If age is 20 -> True
# If age is 15 -> False

# NOTE 9:
# The program checks conditions from top to bottom.
# Once a condition becomes True,
# the remaining conditions are skipped.

# NOTE 10:
# Indentation is very important in Python.
# Code inside if, elif, and else blocks
# must be properly indented.

# Example:
# if age >= 18:
#     print("Adult")