values = []
for _ in range(4):
    val = int(input("Enter an integer: "))
    values.append(val)

total = sum(values)
avg = total / 4
prod = 1
for val in values:
    prod *= val

min_val = min(values)
max_val = max(values)

print(f"sum = {total}")
print(f"average = {avg}")
print(f"product = {prod}")
print(f"smallest = {min_val}")
print(f"largest = {max_val}")
