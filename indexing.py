#string indexing = accessing elements of a sequence using []
# [start: end :step]

phone = "23456-23456-35467-4567"

print(phone[0:20])
print(phone[:23])
#if you dont give an start point the computer will think 0 as its starting point
#this goes same for the start and no end
print(phone[12:])
# negative numbers can also be used for starting from behind
print(phone[-9:-11])
# steps are used for thoses when you want to get the vaule from every specific place
print(phone[::3])
