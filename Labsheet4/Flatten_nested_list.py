nested = [[1,2], [3,4], [5,6]]
flat = []
for sub in nested:
    for val in sub: flat.append(val)
print("Nested:", nested)
print("Flattened:", flat)
