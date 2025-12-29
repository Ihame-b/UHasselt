
def sort_tuple(t):
    '''
    Sorts a tuple of tuples based on the first value in each sub-tuple.
    
    Parameters:
    t (tuple): A tuple containing multiple sub-tuples.

    Returns:
    tuple: A new tuple with sub-tuples sorted by the first value.
    '''
    # Use the sorted() function to sort the tuples.
    # The key argument is set to a lambda function that retrieves the first value of each sub-tuple.
    sorted_t = sorted(t, key=lambda x: x[0])
    
    # Convert the sorted list back into a tuple to match the input format.
    return tuple(sorted_t)