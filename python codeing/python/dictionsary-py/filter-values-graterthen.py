# Filter Values Greater Than 50

# Input:
# {"a": 45, "b": 75, "c": 60, "d": 30}

# Output:
# {"b": 75, "c": 60}

data= {"a": 45, "b": 75, "c": 60, "d": 30}
result={}
for key,values in data.items():
    if values > 50:
        result[key] = values
print(result)