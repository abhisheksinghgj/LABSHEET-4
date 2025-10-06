data = {'x': 1, 'y': 2, 'z': 3}
inverted = {}
for k, v in data.items():
    inverted[v] = k
print("Inverted:", inverted)
