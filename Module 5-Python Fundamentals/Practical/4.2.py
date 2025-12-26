 #Write a Python program to check if a number is prime using if_else. 

nu1=int(input("enter the number"))

if nu1 >1:
    for i in range(2,nu1):
        if nu1 % i==0:
            print(nu1,"is not prime number")
            break
        else:
            print(nu1,"number is a prime")
else:
    print(nu1,"number is not prime ")
