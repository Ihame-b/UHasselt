
def count_duplicates(s):
    # Split the sentence into words
    words = s.split()
    
    # Create a dictionary to count occurrences of each word
    word_count = {}
    
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    
    # Filter out words that appear more than once and create a list of tuples
    duplicates = [(word, count) for word, count in word_count.items() if count > 1]
    
    # Sort the list based on the first element of the tuple (the word)
    duplicates.sort(key=lambda x: x[0])
    
    return duplicates
