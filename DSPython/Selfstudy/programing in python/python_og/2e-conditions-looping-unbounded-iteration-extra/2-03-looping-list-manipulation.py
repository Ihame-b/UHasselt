
number1 = int(input(''))
number2 = int(input(''))
number3 = int(input(''))
number4 = int(input(''))
number5 = int(input(''))
number1_square = number1 ** 2  
number2_square = number2 ** 2  
number3_square = number3 ** 2  
number4_square = number4 ** 2  
number5_square = number5 ** 2  
print(f"{number1}", number1_square)
print(f"{number2}", number2_square)
print(f"{number3}", number3_square)
print(f"{number4}", number4_square)
print(f"{number5}", number5_square)
sum = number1 + number2 + number3 + number4 + number5
product_squares = number1_square * number2_square * number3_square * number4_square * number5_square

print("sum of numbers:", sum)
print("product of squares:", product_squares)