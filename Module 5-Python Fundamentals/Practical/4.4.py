# Write a Python program to check if a person is eligible to donate blood using a nested if.

age=int(input("enter the age"))
weight=float(input("enter your weight"))



if age >=18:
    if weight >=50:
        print("you are eligible is blood donate")
    else:
        print("you are not eligible blood donat because your weight is not 50+")
else:
    print("you are not eligible blood donat because your age is not 18+")        