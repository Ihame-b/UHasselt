def encode(s, n):
    pass


def decode(s, n):
    pass

def encode(s, n):
    encoded_str = ''
    for char in s:
        if 'a' <= char <= 'z':  # Check for lowercase letters
            # Shift character and wrap around the alphabet
            encoded_char = chr((ord(char) - ord('a') + n) % 26 + ord('a'))
            encoded_str += encoded_char
        elif 'A' <= char <= 'Z':  # Check for uppercase letters
            # Shift character and wrap around the alphabet
            encoded_char = chr((ord(char) - ord('A') + n) % 26 + ord('A'))
            encoded_str += encoded_char
        else:
            # Non-alphabet characters remain unchanged
            encoded_str += char
    return encoded_str

def decode(s, n):
    # To decode, we just reverse the shift by -n
    return encode(s, -n)