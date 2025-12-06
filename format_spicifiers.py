#format specifiers = {value:flag} format the value based of what flag its given

#.(number)f = round to that many decimal points
#:(number) = allocate that many space
#:03 = allocate and zero pad that many spaces
#:> = left justify
#:< = right justify
#:^ = centre align
#:+ = use a plus sign to indicate positive value
#:= = place sign to leftmost position
#: = leave space before a positive numbers
#:, = comma separator

price1 = 3.14519
price2 = -2314.567
price3 = 2145.345

print(f"price 1 is {price1:.2f}")
print(f"price 2 is {price2:.2f}")
print(f"price 3 is {price3:.2f}")
