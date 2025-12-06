
operator = input("ente a operator:")
num1 = float(input("enter a first number:"))
num2 = float(input("enter a second number:"))

if operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "*":
    print(num1 * num2)

elif operator == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Invalid")
else:
    print("invalid operator")