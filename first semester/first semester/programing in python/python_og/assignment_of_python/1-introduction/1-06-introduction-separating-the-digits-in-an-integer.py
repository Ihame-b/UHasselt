# write your code here

# Prompt user to input a five-digit number and convert it to integer
number = int(input("Enter a five-digit integer: "))

# Extract first digit by dividing by 10000 (gets leftmost digit)
one_digit = number // 10000

# Get remainder after 10000 division, then divide by 1000 to get second digit
two_digit = (number % 10000) // 1000

# Get remainder after 1000 division, then divide by 100 to get third digit
three_digit = (number % 1000) // 100

# Get remainder after 100 division, then divide by 10 to get fourth digit
four_digit = (number % 100) // 10

# Get remainder after dividing by 10 to get the last digit
five_digit = number % 10

# Print all extracted digits with spaces between them
print(one_digit, two_digit, three_digit, four_digit, five_digit)

