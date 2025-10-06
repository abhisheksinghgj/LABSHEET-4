data = {'a': 1, 'b': 2, 'c': 3}
key = input("Enter key to remove: ")
if key in data:
    del data[key]
    print("After removal:", data)
else:
    print("Key not found!")
