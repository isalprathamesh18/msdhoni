#calculate Net salary

BP = int(input("Basic pay salary:"))
HRA = int(0.1*BP)
print("HRA is:",HRA)
TA = int(.05*BP)
print("TA is:",TA)
GS = BP+HRA+TA
print("Gaross salary is:",GS)
TAX =int(.02*GS)
print("TAX is:",TAX)
NET = GS-TAX
print("net salary is:",NET)