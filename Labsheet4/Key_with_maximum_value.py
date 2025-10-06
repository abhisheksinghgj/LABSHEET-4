data = {'a': 50, 'b': 20, 'c': 70}
max_key = list(data.keys())[0]
for k in data:
    if data[k] > data[max_key]: max_key = k
print("Key with max value:", max_key, "=", data[max_key])
