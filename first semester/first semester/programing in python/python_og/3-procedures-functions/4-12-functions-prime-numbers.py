def is_prime(x):
    pass


def all_primes_upto(x):
    pass


def factorize(x):
    pass

'''
A collection of functions for working with prime numbers:
- is_prime(x): Determines if a number is prime
- all_primes_upto(x): Lists all primes up to a given number
- factorize(x): Computes the prime factorization of a number
'''

def is_prime(x):
    '''
    Determines whether x is a prime number.
    
    Parameters:
        x (int): The number to check
    
    Returns:
        bool: True if x is prime, False otherwise
    '''
    # Handle cases less than 2 (not prime by definition)
    if x < 2:
        return False
    
    # Check for divisibility up to square root of x
    # We only need to check up to sqrt(x) since if x is divisible by something larger,
    # it would also be divisible by something smaller
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            return False
    
    return True

def all_primes_upto(x):
    '''
    Computes and prints all prime numbers <= x.
    
    Parameters:
        x (int): Upper bound for finding primes
    '''
    # Check each number up to x
    for num in range(2, x + 1):
        if is_prime(num):
            print(num)

def factorize(x):
    '''
    Computes and prints the prime factorization of x.
    
    Parameters:
        x (int): The number to factorize
    '''
    # Handle edge case
    if x < 2:
        return
    
    # Start with smallest prime factor
    current = x
    factor = 2
    
    # Continue until we've fully factored the number
    while current > 1:
        if current % factor == 0:
            print(factor)
            current //= factor
        else:
            # If current factor doesn't divide, move to next potential prime
            factor += 1 if factor == 2 else 2