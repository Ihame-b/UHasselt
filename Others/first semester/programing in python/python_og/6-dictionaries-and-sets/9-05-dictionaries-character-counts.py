def character_counts(s):
    pass
def character_counts(s):
    # Initialize a dictionary to store character counts
    char_count = {}
    
    # Convert the sentence to lowercase and iterate over each character
    for char in s.lower():
        # Ignore spaces
        if char != ' ':
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    
    # Convert the dictionary to a sorted list of tuples
    sorted_counts = sorted(char_count.items())
    
    return sorted_counts