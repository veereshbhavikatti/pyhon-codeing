num=[122,2,23,5,41,2,7,4]

for i in range(len(num)):
    for j in range(i +1 ,len(num)):
        if num[i] > num[j]:
            num[i], num[j] = num[j], num[i]
print(num)
                   