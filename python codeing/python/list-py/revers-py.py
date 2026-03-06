# with using the splice method
# name="veersrh is the boy"
# result=(" ".join(name.split()[::-1]))
# print(result)

name=input("enter the string").split()
revers=""
for i in name:
    revers = i  +" " + revers
print((revers))