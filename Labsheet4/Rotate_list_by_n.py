size = int(input("Enter list size: "))
if size > 0:
    lst = [int(input(f"Enter element {i+1}: ")) for i in range(size)]
    n = int(input("Enter rotation count: "))
    n = n % size
    rotated = lst[n:] + lst[:n]
    print("Original:", lst)
    print("Rotated :", rotated)
else:
    print("Invalid size!")
