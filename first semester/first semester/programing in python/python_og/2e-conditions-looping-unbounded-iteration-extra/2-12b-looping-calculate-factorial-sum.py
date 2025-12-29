# write your code here

number = int(input(""))
sum_factorials = 0

# Calculate sum of factorials from 1 to number
for n in range(1, number + 1):
    # Calculate factorial for current number n
    result = 1
    for i in range(1, n + 1):
        result = result * i
    sum_factorials += result

print(sum_factorials)
