# even number
listA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for number in listA:
    if number % 2 == 0:
        print(number)
# prime number (number which divisible by one and by its self)

number = 5

for i in range(2, number):
    if number % i == 0:
        print("not prime number")
        break
else:
    print("prime")
