# nested loop = A loop within another loop (outer, inner)
# outer loop:
#    inner_loop:

for x in range(1, 4):
    for y in range(1, 11):
        print(y, end=",")
    print()

# NOTE 1:
# A Nested Loop means a loop inside another loop.

# Structure:
# outer loop:
#     inner loop

# NOTE 2:
# The outer loop controls
# how many times the inner loop runs.

# Example:
# for x in range(3):
#     for y in range(5):
#         print(y)

# The inner loop runs completely
# for every iteration of the outer loop.

# NOTE 3:
# In this program:

# for x in range(1, 4):

# The outer loop runs from:
# 1 to 3

# Total outer loop iterations:
# 3 times

# NOTE 4:
# The inner loop:

# for y in range(1, 11):

# runs from:
# 1 to 10

# Total inner loop iterations:
# 10 times for each outer loop cycle.

# NOTE 5:
# Total executions:

# Outer loop runs 3 times
# Inner loop runs 10 times each

# Total:
# 3 × 10 = 30 iterations

# NOTE 6:
# end="," changes the default behavior of print().

# Normally:
# print() moves to a new line.

# Example:
# print(1)
# print(2)

# Output:
# 1
# 2

# NOTE 7:
# Using end=","

# Example:
# print(1, end=",")
# print(2)

# Output:
# 1,2

# Meaning:
# Do not move to a new line,
# instead end with a comma.

# NOTE 8:
# print() without arguments prints a blank line.

# Example:
# print()

# It is used here to move to the next row
# after the inner loop finishes.

# NOTE 9:
# Output of this program:

# 1,2,3,4,5,6,7,8,9,10,
# 1,2,3,4,5,6,7,8,9,10,
# 1,2,3,4,5,6,7,8,9,10,

# NOTE 10:
# Nested loops are commonly used for:
# - Patterns
# - Tables
# - Matrices
# - Grids
# - Games
# - Coordinates

# NOTE 11:
# The outer loop usually handles rows,
# while the inner loop handles columns.

# NOTE 12:
# Indentation is very important
# in nested loops.

# Example:
# for x in range(3):
#     for y in range(3):
#         print(y)

# The inner loop must be indented
# inside the outer loop.

# NOTE 13:
# Loop variables should usually have
# different names.

# Example:
# x for outer loop
# y for inner loop

# This avoids confusion.

# NOTE 14:
# range(start, stop) includes the start value
# but excludes the stop value.

# Example:
# range(1, 4)

# Output sequence:
# 1, 2, 3