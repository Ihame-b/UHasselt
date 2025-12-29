# write your code here

# Some investment advisors say that it’s reasonable to expect a 7% return over the long term in the stock market. Take in an amount to be invested from the user and calculate how much money you’ll have after 10, 20 and 30 years. Use the following formula for determining these amounts:

# where
# p is the original amount invested (i.e., the principal of $1000),
# r is the annual rate of return (7%),
# n is the number of years (10, 20 or 30) and
# a is the amount on deposit at the end of the nth year.

# Print out the resultant values as shown in the example below, you can ignore everything after the decimal point:

# Example
# Input:

# 1000
# Output:

# 10 years = 1967
# 20 years = 3869
# 30 years = 7612


r = 0.07
years_ten = 10
years_twety = 20
years_thirty = 30
principal = float(input("Enter the amount to be invested: "))
amount_10_years = principal * (1 + r) ** years_ten
amount_20_years = principal * (1 + r) ** years_twety
amount_30_years = principal * (1 + r) ** years_thirty
print(f"10 years = {int(amount_10_years)}")
print(f"20 years = {int(amount_20_years)}")
print(f"30 years = {int(amount_30_years)}")
