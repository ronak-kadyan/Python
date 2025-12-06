# normal arthematic operations which include additiion,subtraction,multiplication and division
# also we can find the solution for powers like 3^2 = 9 it is done by writing code like in line 9 and 10
# these operations can be done without importing math module
# last operations left is modules which gives remanders

#X = 69

#X = X + 2
#X += 2
#X = X - 2
#X -= 2
# X = X ** 2
#X **= 2

#print(X)

import math

radius = float(input("enter radius: "))

circumference = 2 * math.pi * radius
area = math.pi * (radius ** 2)

print(f"the circumference of the circle is : {round(circumference,2)} cm")
print(f"area of the circle is : {round(area,2)}")

a = float(input("enter side a: "))
b = float(input("enter side b: "))

c = math.sqrt(pow(a, 2) + pow(b ,2))

print(f"the area of the triangle is : {round(c,2)}")

