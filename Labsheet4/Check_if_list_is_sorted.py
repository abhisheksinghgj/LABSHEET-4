lst = [int(x) for x in input("Enter numbers: ").split()]
sorted_flag = True
for i in range(len(lst)-1):
    if lst[i] > lst[i+1]:
        sorted_flag = False
        break
print("List is sorted:", sorted_flag)
