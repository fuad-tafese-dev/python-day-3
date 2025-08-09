print("Welcome to Python Pizza Delivers ! ")
size = input("What Size Pizza do you want ? S, M, or L ")
add_pepperoni = input("Do you want pepperoni ? Y or N ")
extra_cheese = input("Do you want extra cheese ? Y or N ")
bill = 0
if size == 'S':
    bill = 15
if size == 'M':
    bill = 20
if size == 'L':
    bill = 25
if add_pepperoni == 'Y' and size == 'S':
    bill += 2
if add_pepperoni == 'Y' and (size == 'M' or size == 'L'):
    bill += 3
if extra_cheese == 'Y':
    bill += 1

print(f"your final bill is: ${bill}.")


