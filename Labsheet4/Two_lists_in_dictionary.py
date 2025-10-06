keys = input("Enter keys: ").split()
values = input("Enter values: ").split()
dictionary = {}
for i in range(min(len(keys), len(values))):
    dictionary[keys[i]] = values[i]
print("Dictionary:", dictionary)
