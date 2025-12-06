weight = float(input("enter the weight: "))
unit = input("enter the unit (K/P): ")

if unit == "K":
    weight *= 2.205
    unit = "Lbs"
    print(f"your new weight is {weight:.2f} {unit}")

elif unit == "P":
    weight /= 2.205
    unit = "kgs"
    print(f"your new weight is {weight:.2f} {unit}")

else:
    print("invalid unit")

