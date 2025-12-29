# write your code here
a=int(input("Enter Value of a"))
b=int(input("Enter Value of b"))
c=int(input("Enter Value of c"))
for i in range(a, b+1):
    total = 0
    print(1, i, end=" ")
    for k in range(2, c+1):
        power = 1
        for j in range(k):
            power *= i
        print(power, end=" ")
        total += power
    total += 1+i
    print("sum", total) 