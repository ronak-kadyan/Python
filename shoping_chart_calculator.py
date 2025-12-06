item = input("enter an item:")
price = float(input("enter price:"))
quantity = int(input("enter quantity:"))


total = price * quantity
print(f"you have bought this much {quantity} of {item} at ${total} ")
