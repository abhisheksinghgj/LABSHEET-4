data = {'c': 3, 'a': 1, 'b': 2}
sorted_dict = {}
for key in sorted(data.keys()):
    sorted_dict[key] = data[key]
print("Original:", data)
print("Sorted  :", sorted_dict)
