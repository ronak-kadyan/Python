
unit = input("enter unit (C/F): ")
temp = float(input("Enter the temperature:"))

if unit == "C":
    temp = (9 * temp)/ 5 + 32
    unit = "fahrenheit"
    print(f"the new temperature is {temp}{unit}")

elif unit == "F":
    temp = (temp - 32) * 5/9
    unit = "celsius"
    print(f"the new temperature is {temp}{unit}")

else :
    print("invalid unit")
    