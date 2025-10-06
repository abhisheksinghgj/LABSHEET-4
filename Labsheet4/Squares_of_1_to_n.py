n = int(input("Enter n: "))
if n > 0:
    squares = [i*i for i in range(1, n+1)]
    print("Squares:", squares)
else:
    print("Enter positive number!")
