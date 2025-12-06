principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = int(input("enter a principle amount: "))
    if principle <= 0:
        print("principle cannot be less than or equal  zero")

while rate <= 0:
    rate = float(input("enter a rate amount: "))
    if rate <= 0:
        print("rate cannot be less than or equal  zero")

while time <= 0:
    time = int(input("enter a time amount: "))
    if time <= 0:
        print("time cannot be less than or equal  zero")

total = principle * (1 + rate/100) ** time
print(f"balance after {time} years is ${total:.2f}")