height = input("enter your height in m: ")
weight = input("enter your height in kg: ")
k = float(weight)/float(height)**2,
result = "{:.2f}".format(k)
if result < 18.50:
    print(f"your bmi is {result}, you are under weight")
elif result < 25.00:
    print(f"your bmi is {result}, you have a normal weight")
elif result < 30.00:
    print(f"your bmi is {result}, you are over weight")
elif result < 35.00:
    print(f"your bmi is {result}, you are obese")
elif result >= 35.00:
    print(f"your bmi is {result}, you are clinically obese")
