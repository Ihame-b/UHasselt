# write your code here

'''
This program counts the number of even digits in a given number.
Even digits are: 0, 2, 4, 6, 8
We'll process each digit by converting to string for easier iteration.
'''

def count_even_digits(number):
    # Convert number to string for easy digit processing
    num_str = str(number)
    
    # Initialize counter for even digits
    count = 0
    
    '''
    Loop through each digit in the number
    Convert each digit back to integer and check if it's even
    '''
    for digit in num_str:
        # Convert character to integer
        digit_int = int(digit)
        
        # Check if digit is even using modulo operator
        if digit_int % 2 == 0:
            count += 1
    
    return count

# Read input number
number = int(input())

# Get and print count of even digits
result = count_even_digits(number)
print(result)