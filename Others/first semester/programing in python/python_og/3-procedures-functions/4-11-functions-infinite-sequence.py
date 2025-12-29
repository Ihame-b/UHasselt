def create_sequence(string, index, length):
    pass
'''
This function creates a sequence from a finite string treated as an infinite sequence
by wrapping around at the start and end of the string.

Parameters:
    string (str): The input string to be repeated
    index (int): Starting position in the infinite sequence (can be negative)
    length (int): Length of the sequence to return

Returns:
    str: The generated sequence of specified length starting from given index

Examples:
    create_sequence("word", -3, 9) returns 'ordwordwo'
    create_sequence("word", -5, 15) returns 'dwordwordwordwo'
'''
def create_sequence(string, index, length):
    # Handle empty string or zero length cases
    if not string or length <= 0:
        return ""
    
    # Calculate the actual starting position using modulo
    # This handles both positive and negative indices
    str_len = len(string)
    start_pos = index % str_len
    
    # Calculate how many complete strings we need
    # and how many additional characters
    result = []
    
    # First part: characters from start_pos to end of first string
    first_part = string[start_pos:]
    result.append(first_part)
    
    # Calculate remaining length needed
    remaining_length = length - len(first_part)
    
    # Add complete strings as needed
    while remaining_length > 0:
        if remaining_length >= str_len:
            result.append(string)
            remaining_length -= str_len
        else:
            result.append(string[:remaining_length])
            remaining_length = 0
    
    # Join all parts and return exactly the requested length
    return ''.join(result)[:length]