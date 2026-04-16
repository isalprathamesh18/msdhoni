# def mul_table(n):
#     for i in range(1,11):
#      print(f"{n} X {i} = {n*i}")

def sater_print(n):
    for i in range(n,0,-1):
       for j in range(i):
        print(i*"*",end="")
        print()

print(sater_print(5))
 