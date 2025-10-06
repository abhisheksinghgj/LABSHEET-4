data = {'a': 30, 'b': 10, 'c': 20}
sorted_dict = {}
for k in sorted(data, key=lambda x: data[x]):
    sorted_dict[k] = data[k]
print("Original:", data)
print("Sorted by values:", sorted_dict)
