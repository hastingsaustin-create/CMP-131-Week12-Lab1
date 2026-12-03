#Austin Hastings
#CMP-131-86520
#Week12
#Lab1
#String_man
#3 DEC 2026
start = input("Enter a phrase: ")
second = (start.strip())
print("Original text: " , start)
print("Stripped text: " , second)

print("Length of string is: " , len(second))
print("First character: " , second[0])
print("Last character: " , second[-1])

print("First five characters: " , second[:6])
print("Last five characters: " , second[5:])
print("Characters 2 through 6: " , second[2:7])

third = second
print("Uppercase: " , third.upper())
print("Lowercase: " , third.lower())

fourth = third
print(fourth.replace("world", "Python"))
