
def sum_tuples(tuple_a, tuple_b, tuple_c):
    '''
    Sums three tuples element-wise.
    
    Parameters:
    tuple_a (tuple): The first tuple.
    tuple_b (tuple): The second tuple.
    tuple_c (tuple): The third tuple.

    Returns:
    tuple: A new tuple containing the element-wise sums of the input tuples.
    '''
    # Use a list comprehension with the zip() function to sum corresponding elements from the three tuples.
    # zip() groups elements from the tuples at the same position into pairs (or triplets).
    result = [a + b + c for a, b, c in zip(tuple_a, tuple_b, tuple_c)]
    
    # Convert the list of sums back into a tuple and return it.
    return tuple(result)