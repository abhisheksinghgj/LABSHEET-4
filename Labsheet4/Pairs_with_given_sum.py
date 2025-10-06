lst = [int(x) for x in input("Enter numbers: ").split()]
target = int(input("Enter target sum: "))
print("Pairs:")
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] + lst[j] == target:
            print(lst[i], "+", lst[j], "=", target)
