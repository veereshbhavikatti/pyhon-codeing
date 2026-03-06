marks={'math': 90, 'english': 85, 'science': 95}
max_values=None
max_key=None

for i in marks:
    if max_values is None or marks[i] > max_values:
        max_values = marks[i]
        max_key= i

print(max_values)
print(max_key)