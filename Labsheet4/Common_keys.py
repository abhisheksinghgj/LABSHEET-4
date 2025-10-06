d1 = {'a': 1, 'b': 2, 'c': 3}
d2 = {'b': 20, 'c': 30, 'd': 40}
common = []
for k in d1:
    if k in d2: common.append(k)
print("Common keys:", common)
