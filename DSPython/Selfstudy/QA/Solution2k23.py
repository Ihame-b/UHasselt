#  Question 1. Make a function prime_sub_string that, given a string, returns a
# list that only contains the characters of the given string that occur at a position
# that is a prime number.
# Example:
# >>> prime_sub_string(“Hello World!”)
# [’l’, ’l’, ’ ’, ’o’, ’!’]

def prime_sub_string(s):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    result = []
    for i, ch in enumerate(s):
        if is_prime(i):
            result.append(ch)
    return result

#Return characters at Fibonacci-number indices in a string.
# >>> fib_sub_string("Hello World")
# ['H', 'e', 'e', 'l', 'l', ' ', 'r']
# >>> fib_sub_string("abcdefghijklmno")
# ['a', 'b', 'b', 'c', 'd', 'f', 'i', 'n']

def fib_sub_string(s):
    # Generate Fibonacci numbers up to len(s)
    fib = [0, 1]
    while fib[-1] < len(s):
        fib.append(fib[-1] + fib[-2])
    
    # Remove duplicates if any and take only indices within the string length
    fib_indices = sorted(set(fib))
    result = [s[i] for i in fib_indices if i < len(s)]
    return result



# Question 2. Write a function un_fold_dict that takes a dictionary and returns
# a set of two lists in a way the keys of the given dictionary are in the first list and
# the values in the second list.
# Example:
# >>> un_fold_dict({’Ten’: 10, ’Twenty’: 20, ’Thirty’: 30})
# ([’Ten’, ’Twenty’, ’Thirty’], [10, 20, 30])

def un_fold_dict(d):
    keys = []
    values = []
    for k, v in d.items():
        keys.append(k)
        values.append(v)
    return keys, values

#Convert two lists into a dictionary (first list as keys, second as values).
def list_to_dict(keys, values):
    return {keys[i]: values[i] for i in range(len(keys))}


# Question 3. Write a function all_different that given a set s and two optional
# arguments start and end, check whether all values in s from position start up to
# and including end, are different.
# Example:
# >>> all_different((31, 32, 33))
# True
# >>> all_different((34, 34, 44))
# False
# >>> all_different((34, 43, 43), start=0, end=1)
# True
# >>> all_different((34, 34, 44), start=0, end=2)
# False
# >>> all_different(("a", "a", "a"), start=1, end=1)

def all_different(s, start=0, end=None):
    if end is None:
        end = len(s) - 1

    sub = s[start:end+1]
    return len(sub) == len(set(sub))

#Check if all elements in a slice are the same.
# >>> all_the_same((34,34,34))
# True
# >>> all_the_same((34,34,44))
# False
# >>> all_the_same((34,34,44), start=0, end=1)
# True
# >>> all_the_same((34,34,44), start=0, end=2)
# False
# >>> all_the_same((34,34,44), start=0, end=0)
# True
# >>> all_the_same((34,34,34), start=-1, end=10)
# True

def all_the_same(s, start=0, end=None):
    if end is None:
        end = len(s) - 1
    # Adjust start and end to be within valid range
    start = max(start, 0)
    end = min(end, len(s) - 1)
    
    if start > end:
        return False
    
    sub = s[start:end+1]
    return len(set(sub)) == 1



# Question 4. Write a function even_index_values that takes a list and returns a new list containing only the values located at even indices of the original list.
# Example:
# >>> even_index_values([10, 21, 32, 43, 54, 65])
# [10, 32, 54]
# >>> even_index_values(["a", "b", "c", "d"])
# ['a', 'c']

def even_index_values(lst):
    return [lst[i] for i in range(0, len(lst), 2)]

# Question 5. Write a function reverse_dict that takes a dictionary and returns a new dictionary where each key becomes a value and each value becomes a key.
# You may assume that all values are unique and hashable.
# Example:
# >>> reverse_dict({"a": 1, "b": 2, "c": 3})
# {1: "a", 2: "b", 3: "c"}

def reverse_dict(d):
    return {v: k for k, v in d.items()}

# Question 6. Write a function unique_slice that given a tuple or list t and two integers start and end, returns True if all values in t[start:end] are unique, otherwise returns False.
# Example:
# >>> unique_slice([1, 2, 3, 4], 0, 4)
# True
# >>> unique_slice([1, 2, 2, 3], 0, 3)
# False
# >>> unique_slice(("x", "y", "z"), 1, 3)
# True

def unique_slice(t, start, end):
    sub = t[start:end]
    return len(sub) == len(set(sub))


# Question 7. Write a function replace_at_primes that takes a string and a character, and returns a new string where every character whose index is a prime number is replaced by the given character.
# Example:
# >>> replace_at_primes("abcdefghij", "*")
# "a*c*e*g*i"

def replace_at_primes(s, char):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    new_s = ""
    for i, ch in enumerate(s):
        if is_prime(i):
            new_s += char
        else:
            new_s += ch
    return new_s


# Question 8. Write a function zip_to_dict that takes two lists of equal length and returns a dictionary where the first list contains the keys and the second list contains the values.
# Example:
# >>> zip_to_dict(["red", "green", "blue"], [1, 2, 3])
# {"red": 1, "green": 2, "blue": 3}

def zip_to_dict(keys, values):
    return {keys[i]: values[i] for i in range(len(keys))}


# Question 9. Write a function has_duplicates that takes any sequence (list, tuple, string) and returns True if it contains at least one duplicate element, otherwise False.
# Example:
# >>> has_duplicates([1, 2, 3, 4])
# False
# >>> has_duplicates([1, 2, 2, 3])
# True
# >>> has_duplicates("hello")
# True

def has_duplicates(seq):
    return len(seq) != len(set(seq))

