char=input("enter the data type values::")
if char =="true" or char == "false":
    print("bool")
elif "." in char:
    print("float")
elif char.isdigit():
    print("int")
else:
    print("string")