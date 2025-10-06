lst = [int(x) for x in input("Enter numbers: ").split()]
product = 1
for n in lst: product *= n
print("List:", lst)
print("Product =", product)
