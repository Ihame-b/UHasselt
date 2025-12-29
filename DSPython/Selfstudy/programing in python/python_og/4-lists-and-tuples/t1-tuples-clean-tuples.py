
def clean_tuple(tpl):
    result = []  # Initialize an empty list to store unique items

    # Loop through each element in the tuple
    for i in range(len(tpl)):
        # Check if the item is already in the result list
        if tpl[i] not in result:
            # If not, add it to the result list using simple assignment
            result = result + [tpl[i]]  # Concatenate the current list with the new item
    
    # Convert the result list back to a tuple and return
    return tuple(result)
