# conditional operators = A one line code shortcut for if else statement
#                         print or assign one of two values based on a condition
#                         x if condition is Y

num = 5
a = 6
b = 7
age = 25

result = "EVEN" if num % 2 == 0 else "ODD"
max_num = a if a > b else b
min_num = a if a < b else b
status = "Adult" if age >= 18 else "Child"

print(result)
print ("Positive" if num > 0 else "Negative")
print(max_num)
print(min_num)
print(status)
