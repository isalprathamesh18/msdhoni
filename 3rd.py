#Write a program to check whether a number is prime or not.
n=int(input("enter the to check prime or not:"))
if (n%3==0 and n%2==0):
    print("not prime")
else:
    print("prime")