username = input("enter your username: ")

if len(username) > 12:
    print("username too long")

elif not username.find(" ") == -1:
    print("username must not have any spaces")

elif not username.isalpha():
    print("username must not have any numbers")

else:
    print(f"welcome {username}")