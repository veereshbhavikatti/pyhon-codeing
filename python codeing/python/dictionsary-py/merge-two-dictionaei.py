# Merge Two Dictionaries (Add Common Values)

# Input:
# Dict1 = {"a": 10, "b": 20}
# Dict2 = {"b": 5, "c": 15}

# Output:
# {"a": 10, "b": 25, "c": 15}

Dict1 = {"a": 10, "b": 20}
Dict2 = {"b": 5, "c": 15}

result={}
for i in Dict1:
    result[i] = Dict1[i]
for i in Dict2:
    if i in result:
        result[i] += Dict2[i]
    else:
        result[i] = Dict2[i]
print(result)