lst = [int(x) for x in input("Enter numbers: ").split()]
positive = []
for num in lst:
    if num >= 0: positive.append(num)
print("Original:", lst)
print("Without negatives:", positive)
