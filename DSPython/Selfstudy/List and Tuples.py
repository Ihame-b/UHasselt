## Manually compute the median of a list.
def median(lst):
    # manual sort
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[j] < lst[i]:
                lst[i], lst[j] = lst[j], lst[i]

    n = len(lst)
    mid = n // 2

    if n % 2 == 1:
        return lst[mid]
    else:
        return (lst[mid] + lst[mid - 1]) / 2

print(median([7,1,3,9]))

## Flatten a 2D list.
def flatten(matrix):
    result = []
    for row in matrix:
        for value in row:
            result.append(value)
    return result

print(flatten([[1,2],[3,4],[5,6]]))

## Remove all even numbers from a list.
def remove_even(lst):
    out = []
    for x in lst:
        if x % 2 != 0:
            out.append(x)
    return out

print(remove_even([1,2,3,4,5,6]))

## Generate a list of squares from 1 to n.
def squares(n):
    result = []
    for i in range(1, n+1):
        result.append(i*i)
    return result

print(squares(5))

## Rotate a list k steps to the right (without slicing).
def rotate(lst, k):
    n = len(lst)
    k = k % n

    for _ in range(k):
        # take last element manually
        last = lst[n-1]
        # shift right
        for i in range(n-1, 0, -1):
            lst[i] = lst[i-1]
        lst[0] = last
    return lst

print(rotate([1,2,3,4,5], 2))

## Manual min and max in a list.
def manual_min_max(lst):
    mn = lst[0]
    mx = lst[0]

    for x in lst:
        if x < mn:
            mn = x
        if x > mx:
            mx = x
    return mn, mx

print(manual_min_max([4,2,9,1,5]))

## Concatenate two tuples without using + operator.
def concat_tuple(a, b):
    result = ()
    
    # add elements from a
    for x in a:
        result = result + (x,)
    
    # add elements from b
    for y in b:
        result = result + (y,)
        
    return result

print(concat_tuple((1,2), (3,4)))

## Find all pairs (i,j) such that i < j and list[i] + list[j] == target.
def pair_sum(lst, target):
    result = []
    n = len(lst)
    for i in range(n):
        for j in range(i+1, n):
            if lst[i] + lst[j] == target:
                result.append((i, j))
    return result

print(pair_sum([1,2,3,4,5], 6))

## Find the longest increasing contiguous subsequence.
def longest_inc(lst):
    best = [lst[0]]
    current = [lst[0]]

    for i in range(1, len(lst)):
        if lst[i] > lst[i-1]:
            current.append(lst[i])
        else:
            if len(current) > len(best):
                best = current
            current = [lst[i]]

    if len(current) > len(best):
        best = current

    return best

print(longest_inc([1,2,3,1,2,5,6,1]))

## Create a new list with cumulative sums.
def cumulative(lst):
    out = []
    total = 0
    for x in lst:
        total += x
        out.append(total)
    return out

print(cumulative([1,3,2,4]))