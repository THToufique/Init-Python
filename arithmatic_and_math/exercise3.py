# hypotenuse of a right angle triangle, the formula will be used: c=√(a²+b²)
import math

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
hypotenuse = math.sqrt(pow(a, 2) + pow(b, 2))
print(f"Hypotenuse = {hypotenuse}")
