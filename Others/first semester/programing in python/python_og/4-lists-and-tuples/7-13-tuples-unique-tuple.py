
def is_unique(t):
    '''
    Checks whether all values in the tuple are unique.
    
    Parameters:
    t (tuple): A tuple containing values to be checked.

    Returns:
    bool: True if all values in the tuple are unique, False otherwise.
    '''
    # Convert the tuple into a set, which removes duplicate values.
    unique_values = set(t)
    
    # Compare the length of the set and the tuple.
    # If they are the same, it means there are no duplicate values in the tuple.
    return len(unique_values) == len(t)
