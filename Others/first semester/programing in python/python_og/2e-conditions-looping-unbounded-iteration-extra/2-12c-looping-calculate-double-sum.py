# write your code here


'''
This program calculates the sum of sums:
∑i=1x∑j=1ij = (∑j=11j) + (∑j=12j) + ... + (∑j=1xj)

For example, if x = 5:
i=1: 1
i=2: 1+2
i=3: 1+2+3
i=4: 1+2+3+4
i=5: 1+2+3+4+5
Total = 35
'''

def calculate_sum(x):
    # Initialize total sum
    total = 0
    
    '''
    For each value of i from 1 to x:
    Calculate the inner sum (∑j=1ij)
    and add it to the total
    '''
    for i in range(1, x + 1):
        # Calculate inner sum for current i
        inner_sum = sum(range(1, i + 1))
        total += inner_sum
    
    return total

# Read input value
x = int(input())

# Calculate and print result
result = calculate_sum(x)
print(result)