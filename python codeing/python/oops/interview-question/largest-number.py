num=[2,34,22,34,55,59]
larger=num[0]
for i in num:
    if i > larger:
        larger = i
print(larger)