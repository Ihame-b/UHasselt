## Count how many digits are in an integer (no string conversion allowed).
def digit_count(n):
    if n == 0:
        return 1
    count = 0
    while n != 0:
        n = n // 10
        count += 1
    return count

print(digit_count(2025))

## Compute integer square root using repeated subtraction.
def integer_sqrt(n):
    count = 0
    odd = 1

    # subtract consecutive odd numbers
    while n >= odd:
        n -= odd
        odd += 2
        count += 1

    return count

print(integer_sqrt(16))

## Write a loop that stops only when sum of numbers exceeds 100.
def exceed_100(lst):
    total = 0
    for x in lst:
        total += x
        if total > 100:
            return total
    return total

print(exceed_100([10,20,30,40,50]))

## Use a while loop to generate Fibonacci numbers up to n.
def fibonacci(n):
    a = 0
    b = 1
    result = []
    while a <= n:
        result.append(a)
        a, b = b, a + b
    return result

print(fibonacci(50))