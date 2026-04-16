import random
computer=random.choice([1,2,3])
youstr=input("Enter your choice:")
youdis={"s":1,"w":2,"g":3}
reverdis={1:"snake",2:"water",3:"gun"}

you = youdis[youstr]

print(f"you choice  {reverdis[you]}  \n computer choice   {reverdis[computer]}")

if(computer==you):
    print("match draw")
else:
    if (computer==1 and you==2):
     print("you lose!!!")
    elif(computer==2 and you==3):
       print("you lose!!!!")
    elif(computer==3 and you==1):
       print("you lose!!")
    else:
       print("you win!!!!")