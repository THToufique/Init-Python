# Python compound interest calculator

principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter the principle amount: "))
    if principle < 0:
        print("Principle can't be less than zero.")
    else:
        break

while True:
    rate = float(input("Enter the rate of interest: "))
    if rate < 0:
        print("Rate of interest can't be less than zero.")
    else:
        break

while True:
    time = int(input("Enter the time in years: "))
    if time < 0:
        print("Time can't be less than zero.")
    else:
        break

total = principle * pow((1 + rate / 100), time)
print(f"Balance after {time} year/s: ${total:.2f}")

# NOTE 1:
# This program calculates Compound Interest.

# Compound Interest means:
# Interest is added to the original amount,
# and future interest is calculated
# on both the original amount and added interest.

# NOTE 2:
# Variables used in this program:

# principle -> Original amount of money
# rate      -> Interest rate
# time      -> Time in years
# total     -> Final balance after interest

# NOTE 3:
# while True: creates an infinite loop.

# Example:
# while True:
#     code

# The loop continues forever
# until "break" is used.

# NOTE 4:
# break is used to immediately stop a loop.

# Example:
# if principle >= 0:
#     break

# Meaning:
# Exit the loop when valid input is entered.

# NOTE 5:
# This program uses Input Validation.

# Input validation ensures that users
# enter acceptable values before continuing.

# NOTE 6:
# float(input()) converts user input
# into a decimal number.

# Example:
# rate = float(input("Enter rate: "))

# This allows values like:
# 5.5
# 2.75
# 10.0

# NOTE 7:
# int(input()) converts user input
# into an integer.

# Example:
# time = int(input("Enter years: "))

# Integer values:
# 1, 2, 5, 10

# NOTE 8:
# Negative values are rejected in this program.

# Example:
# if rate < 0:
#     print("Invalid")

# Meaning:
# Interest rate cannot be negative.

# NOTE 9:
# Formula used for Compound Interest:

# A = P(1 + r/100)^t

# Where:
# A = Final Amount
# P = Principal amount
# r = Interest rate
# t = Time in years

# NOTE 10:
# pow(base, exponent) raises a number
# to a specified power.

# Example:
# pow(2, 3)
# Output: 8

# In this program:
# pow((1 + rate / 100), time)

# calculates compound growth.

# NOTE 11:
# "/" performs division in Python.

# Example:
# rate / 100

# Converts percentage into decimal form.

# Example:
# 5 / 100 -> 0.05

# NOTE 12:
# The final formula:
# principle * pow((1 + rate / 100), time)

# calculates the total balance
# after compound interest.

# NOTE 13:
# f-strings are used for formatted output.

# Example:
# print(f"Balance: ${total:.2f}")

# NOTE 14:
# :.2f formats the number
# to 2 decimal places.

# Example:
# 123.4567 -> 123.46

# Useful for money calculations.

# NOTE 15:
# Example Calculation:

# Principal = 1000
# Rate = 5
# Time = 2

# Formula:
# 1000 * (1 + 5/100)^2

# Result:
# 1102.50

# NOTE 16:
# This program demonstrates:
# - while loops
# - input validation
# - conditions
# - mathematical calculations
# - formatted output
# - float and integer typecasting

# NOTE 17: It can be done in standard way!!