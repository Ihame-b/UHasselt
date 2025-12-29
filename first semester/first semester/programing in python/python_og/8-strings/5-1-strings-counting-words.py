def count_words(string):
    pass
def count_words(string):
    # Initialize a counter for words
    word_count = 0
    word = False  # To track if we are in a word
    
    for char in string:
        # Check if the character is alphabetic
        if char.isalpha():
            if not word:  # If we are not already in a word, it's the start of a new word
                word_count += 1
                word = True  # Now we are inside a word
        else:
            word = False  # We are no longer in a word if the character is not alphabetic
    
    return word_count