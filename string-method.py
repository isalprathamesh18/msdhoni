# name="Pavan" # string are immutable not change
# name[0]= "P"
#1..case conversion methods
# a="onetap"
# print(len(a)) #len use for length of word

# print(a.upper())
# b="print(a.swapcase())"
# print(b.swapcase())
# c="PRATHAMESH ISAL"
# d="pro player"
# print(c.lower())
# print(a.capitalize())
# print(c.title())
# print(d.title())

#2..checking methods(return true/false)

l="  Gmingthing"
print(l.isalpha())
print(l.isdigit()) #only for digit true nither flase
print(l.isalnum()) #only no. and char true nither flase
print(l.isupper()) #only upper case true
print(l.islower()) #only lower case true
print(l.isspace()) #only space bet world true
#searching methods
print(l.find("t"))
print(l.count("h"))
print(l.index("t"))
print(l.startswith("G"))
print(l.endswith("n"))
#replace & modify
print(l.replace("g","y"))
print(l.split())
print(l.lstrip())
print(l.rstrip())
#split & join
print(l.split())
print(l.ljust())