# Write a program that writes out how to pay a given amount of money (in eurocent) with a minimum number of coins (using coins of 2 or 1 euro, or 50, 20, 10, 5, 2, or 1 eurocent).

# Input
# The input consists of a single line containing an integer: the amount of money to be paid (in eurocent).

# Output
# On a separate line for each type of coin, the number of coins necessary to pay the requested amount.

# Example
# Input:

# 589
# Output:

# 2-euros: 2
# 1-euros: 1
# 50c-euros: 1  
# 20c-euros: 1
# 10c-euros: 1
# 5c-euros: 1
# 2c-euros: 2
# 1c-euros: 0


# write your code here
# Get the initial number input from user
number = int(input("Enter the number" ))

# Calculate number of 2 euro coins needed and update remaining amount
euro2 = number//200
print(f"2-euros: {euro2}")
number = number%200

# Calculate number of 1 euro coins needed and update remaining amount  
euro1 = number//100
print(f"1-euros: {euro1}")
number = number%100

# Calculate number of 50 cent coins needed and update remaining amount
euro50c = number//50
print(f"50c-euros: {euro50c}")
number = number%50

# Calculate number of 20 cent coins needed and update remaining amount
euro20c = number//20
print(f"20c-euros: {euro20c}")
number = number%20

# Calculate number of 10 cent coins needed and update remaining amount
euro10c = number//10
print(f"10c-euros: {euro10c}")
number = number%10

# Calculate number of 5 cent coins needed and update remaining amount
euro5c = number//5
print(f"5c-euros: {euro5c}")
number = number%5

# Calculate number of 2 cent coins needed and update remaining amount
euro2c = number//2
print(f"2c-euros: {euro2c}")
number = number%2

# Calculate number of 1 cent coins needed from final remaining amount
euro1c = number//1
print(f"1c-euros: {euro1c}")
