size = int(input("Enter number of elements: "))
if size > 0:
    numbers = [float(input(f"Enter element {i+1}: ")) for i in range(size)]
    total = 0
    for n in numbers: total += n
    print("List:", numbers)
    print("Sum =", total, "Average =", total/size)
else:
    print("Invalid size!")
