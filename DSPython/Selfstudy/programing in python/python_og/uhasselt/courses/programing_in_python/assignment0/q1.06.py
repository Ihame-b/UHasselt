number = int(input("Enter a five-digit integer: "))
one_digit = number // 10000
two_digit = (number % 10000) // 1000
three_digit = (number % 1000) // 100
four_digit = (number % 100) // 10
five_digit = number % 10
print(one_digit, two_digit, three_digit, four_digit, five_digit)
