lst = [int(x) for x in input("Enter numbers: ").split()]
mid = len(lst)//2
print("First half :", lst[:mid])
print("Second half:", lst[mid:])
