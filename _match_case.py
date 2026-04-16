a = int(input("Enter a number between 1 to 10:")) 

match a:  
    case 1:
        print("you won the pen")
    case 2:
        print("you won the car")
    case 7:
        print("you won the bat")
    case 9:
        print ("you won the laptop")
    case _:
        print("better luck next time")
