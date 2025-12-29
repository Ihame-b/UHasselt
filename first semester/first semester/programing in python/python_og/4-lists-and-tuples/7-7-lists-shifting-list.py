def shift(l, n):
    '''
    Shifts elements in a list by n positions.
    
    Parameters:
    l (list): The input list to be shifted
    n (int): Number of positions to shift
           Positive n shifts right
           Negative n shifts left
    
    Returns:
    list: A new list with elements shifted
    
    Example:
    >>> shift([1,2,3,4,5], 2)
    [4,5,1,2,3]
    >>> shift([1,2,3,4,5], -1)
    [2,3,4,5,1]
    '''
    
    # Handle empty list
    if not l:
        return l
        
    # Get length of list
    length = len(l)
    
    # Handle case where n is larger than list length
    # Use modulo to get equivalent shift within list length
    n = n % length
    
    # Return new list: elements from -n to end + elements from start to -n
    return l[-n:] + l[:-n]
