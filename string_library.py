name = input("Enter your name: ")

#len is to see how long your string is (it includes the spaces)
result = len(name)
print(result)

#find it will give the position where the letter is first seen (occurs)
#rfind it is same as find but it gives the last occurance not the first
sesult = name.rfind("a")
print(sesult)

#capatalize function it will change the first letter of the string gets captalizied
name = name.capitalize()
print(name)

#upper used to change all the letters in upper case
#lower used to change all letters into lower case
#isdigit it will return either true or false if the string contains only digits
#isalpha it will return a boolean depending if only containing only alphabeats only
#.count it counts the number of char you want it that is repeated in the given string

