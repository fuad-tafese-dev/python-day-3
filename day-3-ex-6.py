print("Welcome to the Love Calculator!")
name1 = input("what is your name? \n")
name2 = input("what is their name? \n ")
a = name1.lower()
b = name2.lower()
c = a.count('t') + a.count('r') + a.count('u') + a.count('e')
d = b.count('t') + b.count('r') + b.count('u') + b.count('e')
f = a.count('l') + a.count('o') + a.count('v') + a.count('e')
g = b.count('l') + b.count('o') + b.count('v') + b.count('e')
e = c + d
h = f + g
total = (e * 10) + h
if total < 10 or total > 90:
    print(f" Your score is {total}, you go together like coke and mentos. ")
elif (total < 50) and (total > 40):
    print(f" Your score is {total}, you are alright together. ")
else:
    print(f" Your score is {total}.")





