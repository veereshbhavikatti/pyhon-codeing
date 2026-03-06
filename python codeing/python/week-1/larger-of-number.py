# num1=int(input("enter the num5ber"))
# num2=int(input("enter the number"))
# if num1 > num2:

#     print(nu5m1)

# else:
#     print(num2)

n = int(input("Enter the size of the number: "))

num = []

for i in range(n):
    value = int(input(f"Enter number {i+1}: "))
    num.append(value)

largest = max(num)
print(largest, "is the largest element in array")
