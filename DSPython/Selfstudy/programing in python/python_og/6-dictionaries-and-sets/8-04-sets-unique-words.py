
def unique_words(s):
    # Convert the sentence to lowercase and split it into words
    words = s.lower().split()
    
    # Use a set to get unique words
    unique_words_set = set(words)
    
    # Convert the set to a sorted list and return it
    return sorted(unique_words_set)