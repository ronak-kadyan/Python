# logical operators = evaluate at multiplication conditions (or,and,not)
#                   or = at least one condition should be true
#                   and = both conditions should be true
#                   not = inverts the condition (not false, not True)

temp = 25
is_raining = False
is_sunny = True

if temp > 35 or temp < 0 or is_raining:
    print("outdoor event is cancelled.")

else:
    print("outdoor event is not cancelled ")


if temp >= 28 and is_sunny:
    print("sunny")

else:
    print("its not sunny")