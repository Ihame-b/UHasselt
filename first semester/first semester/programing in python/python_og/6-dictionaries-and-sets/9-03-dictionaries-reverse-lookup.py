
def reverse_lookup(d, v):
    '''This function takes a dictionary 'd' and a value 'search_value' as inputs,
    and returns a list of keys that map to the provided 'search_value'.'''
    keys_with_value = []
    for key, value in d.items():
        if value == v:
            keys_with_value += [key]  # Using the '+=' to extend the list with the key
    return keys_with_value
