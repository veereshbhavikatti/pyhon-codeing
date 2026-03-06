num=input("enter the number").split()
res={}

for i in num:
    if i in res:
        res[i] +=1
    else:
        res[i] =1
print(res)