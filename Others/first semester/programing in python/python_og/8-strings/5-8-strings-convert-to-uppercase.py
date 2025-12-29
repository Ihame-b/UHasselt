def convert_to_uppercase(s):
    pass

def convert_to_uppercase(s):
    # Initialize an empty result string
    result = ''
    
    # Iterate over each character in the string
    for char in s:
        # Check if the character is a lowercase letter
        if 'a' <= char <= 'z':
            # Convert the character to uppercase using ord() and chr()
            result += chr(ord(char) - 32)
        else:
            # If it's not a lowercase letter, add it unchanged
            result += char
            
    return result

# Example usage
print(convert_to_uppercase("A simple example string!"))

