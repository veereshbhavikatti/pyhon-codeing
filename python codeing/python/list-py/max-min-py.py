# num=input("enter the number").split()
# max_num=int(num[0])
# min_num=int(num[0])
# for i in num:
#     i=int(i)
#     if i > max_num:
#         max_num = i
        
#     elif i < min_num:
#         min_num = i
# print(max_num,"grater")
# print(min_num, "smaller")
num=[2,8,5,7,88,9]
max_num=num[0]
min_num=num[0]
for i in num:
    if i > max_num:
        max_num =i

    elif i < min_num:
        min_num =i

print(max_num)
print(min_num)