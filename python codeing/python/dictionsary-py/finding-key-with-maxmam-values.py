# Find Key with Maximum Value
# Input:
# {"a": 10, "b": 25, "c": 15}

# Output:
# b

data={"a": 10, "b": 25, "c": 15}
max_values=0
max_key=""
for key, values in data.items():
    if values > max_values:
        max_values = values
        max_key = key
print(max_key)


# with using the metheds

print(max(data, key=data.get))