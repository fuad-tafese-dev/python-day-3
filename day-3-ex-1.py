print("Welcome to the roller coaster!")
height = int(input("what is your height in cm?"))
bill = 0
if height >= 120:
    print("you can ride the roller coaster")
    age = int(input("what is your age? "))
    if age < 12:
        bill += 5
        print("child tickets is are $5")
    elif age <= 18:
        bill += 7
        print("youth tickets are $7")
    elif (age <= 55) and (age >= 45):
        print("you can ride for free")
    else:
        bill += 12
        print("adults tickets are $12")
    want_photo = input("do you want photo ? say 'Y' for yes and 'N' for no")
    if want_photo == 'Y':
        if (age <= 55) and (age >= 45):
            bill += 0
        else:
            bill += 3

    print(f"your final bill is: ${bill}")
else:
    print("sorry, you have to grow taller before you can ride.")