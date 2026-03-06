a={'a':1, 'b':2}
b={'c':3, 'd':4}
result={}
for i in a:
    result[i] = a[i]

for i in b:
    result[i]= b[i]
print(result)