# for loops = execute a block of code a fixed number of time, you can iterate over a range, string, sequence etc.

# for x in range(1, 10):
#     print(x)
# print("Happy new year!")

# for x in range(1, 10, 2):
#     print(x)
# print("Happy new year!")

# for x in reversed(range(1, 11)):
#     print(x)
# print("Happy new year!")

# credit_card = "1234-5678-9012-3456"

# for x in credit_card:
#     print(x)

for x in range(1, 21):
    if x == 13:
        continue
    else:
        print(x)


# NOTE 1:
# A for loop is used to repeat a block of code
# a fixed number of times.

# Syntax:
# for variable in sequence:
#     code

# NOTE 2:
# A for loop can iterate over:
# - ranges
# - strings
# - lists
# - tuples
# - sequences

# NOTE 3:
# range() generates a sequence of numbers.

# Example:
# range(1, 10)

# Output sequence:
# 1, 2, 3, 4, 5, 6, 7, 8, 9

# NOTE 4:
# The ending value in range()
# is NOT included.

# Example:
# range(1, 5)

# Output:
# 1, 2, 3, 4

# NOTE 5:
# range(start, stop, step)

# start -> starting number
# stop  -> ending limit (excluded)
# step  -> increment/decrement value

# Example:
# range(1, 10, 2)

# Output:
# 1, 3, 5, 7, 9

# NOTE 6:
# reversed() reverses a sequence.

# Example:
# reversed(range(1, 11))

# Output:
# 10, 9, 8, ..., 1

# NOTE 7:
# A for loop can iterate through each character
# in a string.

# Example:
# for x in credit_card:
#     print(x)

# This prints one character at a time.

# NOTE 8:
# "x" is called the loop variable.
# It stores the current value during each iteration.

# Example:
# for x in range(5):
#     print(x)

# NOTE 9:
# continue skips the current iteration
# and moves to the next one.

# Example:
# if x == 13:
#     continue

# Meaning:
# Skip printing 13.

# NOTE 10:
# In this program:
# for x in range(1, 21):

# The loop runs from:
# 1 to 20

# because 21 is excluded.

# NOTE 11:
# When x becomes 13:
# continue is executed,
# so 13 is skipped.

# Output:
# 1, 2, 3 ... 12, 14 ... 20

# NOTE 12:
# else is optional in loops and conditions.

# In this program:
# else:
#     print(x)

# Means:
# Print x when x is not 13.

# NOTE 13:
# Indentation is important in for loops.

# Example:
# for x in range(3):
#     print(x)

# NOTE 14:
# for loops are commonly used for:
# - Counting
# - Repeating tasks
# - Iterating through strings
# - Processing lists and data
# - Automation

# NOTE 15:
# Difference between while loop and for loop:

# while loop:
# Runs while a condition is True.

# for loop:
# Runs a fixed number of times
# or over a sequence.