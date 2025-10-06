dict1 = {'a': 10, 'b': 20}
dict2 = {'c': 30, 'd': 40}
merged = dict1.copy()
for k in dict2: merged[k] = dict2[k]
print("Merged Dictionary:", merged)
