def cleanup_spaces(s):
    pass
def cleanup_spaces(s):
    '''This function removes extra spaces from a string, ensuring only one space between words and no spaces at the beginning or the end.'''
    
    # Initialize a new string to store the result
    result = ''
    
    # Variable to keep track of whether the previous character was a space
    in_space = False
    
    # Loop through each character in the input string
    for char in s:
        '''Iterates over each character in the input string.'''
        
        if char != ' ':
            '''If the current character is not a space, add it to the result.'''
            result += char
            in_space = False  # Set the flag to False as we added a non-space character.
        else:
            '''If the current character is a space, check if we should add a space.'''
            if not in_space:
                '''If the previous character was not a space, add one space.'''
                result += ' '
                in_space = True  # Set the flag to True as we added a space.
    
    # Remove leading and trailing spaces (if any) from the result
    if result and result[0] == ' ':
        result = result[1:]  # Remove leading space
    if result and result[-1] == ' ':
        result = result[:-1]  # Remove trailing space
    
    return result
