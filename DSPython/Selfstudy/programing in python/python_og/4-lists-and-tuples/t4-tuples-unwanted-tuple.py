
def remove_tuple_from_list(the_list, the_tuple):
    '''
    This function removes all elements from the given list that are present in the given tuple.

    Parameters:
    the_list (list): The list to be modified.
    the_tuple (tuple): The tuple containing elements to be removed from the list.

    Returns:
    list: The modified list with elements in the tuple removed.
    '''
    # Use a list comprehension to create a new list excluding elements in the tuple
    result = [item for item in the_list if item not in the_tuple]

    # Return the modified list
    return result