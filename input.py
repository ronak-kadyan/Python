# input = a function which allows to take users input and return on the bases of the gven data

name = (input("enter your name : "))
age = int(input("enter your age: "))

print(F"HELLO Mr. {name}")
print(f"your age is {age}")

if age > 18:
    print("you are eligable for voting")
else :
    print("your not eligable for voting")