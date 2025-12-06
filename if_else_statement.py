# if = do something only IF something is true
# else do something else

age = int(input("enter your age: "))

if age >= 18:
    print("you are eligeble to vote")

elif age < 0:
    print("invaild")

else:
    print("you are not eligeble to vote")

#== is used for comparision

response = input("would you like to vote (Y/N):")

if response == "Y":
    print("great job")

else :
    print("bye")
    