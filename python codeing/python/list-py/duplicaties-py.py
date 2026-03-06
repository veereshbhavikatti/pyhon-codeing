# num=[1,2,3,4,2,2,3,]
# result=set(num)
# print(result)
num=input("enter the number").split()
result=[]
for i in num:
    if i not in result:
        result.append(i)
print(result)
        
