data = {'x': 5, 'y': 10}
key = input("Enter key to update: ")
if key in data:
    data[key] = int(input("Enter new value: "))
    print("Updated dictionary:", data)
else:
    print("Key not found!")
