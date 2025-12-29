##Implement a function that behaves like map() manually.

def manual_map(func, lst):
    result = []
    for x in lst:
        result.append(func(x))
    return result

# function to pass
def cube(x):
    return x * x * x

print(manual_map(cube, [1,2,3,4]))
