# Python calculator

operator = input("Enter an operator (+, -, *, /): ")
num1 = float(input("Enter the 1st number: "))
num2 = float(input("Enter the 2nd number: "))

if operator == "+":
    result = num1 + num2
    print(f"The sum of two number is: {round(result, 3)}")
elif operator == "-":
    result = num1 - num2
    print(f"The substraction of two number is: {round(result, 3)}")
elif operator == "*":
    result = num1 * num2
    print(f"The product of two number is: {round(result, 3)}")
elif operator == "/":
    result = num1 / num2
    print(f"The addition of two number is: {round(result, 3)}")
else:
    print(f"{operator} is an invalid operator!!")