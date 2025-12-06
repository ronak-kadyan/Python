#while loop = execute some code WHILE some condition is true

name = input("whats your name: ")

while name == "":
    print ("please enter your name")
    name = input("whats your name: ")

print(f"your name is {name}")

num = int(input("enter a number between 1 and 10: "))

while num < 1 or num > 10:
    print(F"{num} is invalid")
    num = int(input("enter a number between 1 and 10: "))

print (f"{num}")
