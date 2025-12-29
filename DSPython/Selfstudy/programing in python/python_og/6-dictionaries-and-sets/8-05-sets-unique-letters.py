def unique_letters(s1, s2):
    pass
def unique_letters(s1, s2):
    # Convert words to sets of letters
    set1 = set(s1)
    set2 = set(s2)
    
    # Find shared letters, unique to word1, and unique to word2
    shared = sorted(set1 & set2)  # Intersection: shared letters
    unique_to_word1 = sorted(set1 - set2)  # Difference: unique to word1
    unique_to_word2 = sorted(set2 - set1)  # Difference: unique to word2
    
    # Return the results as a list
    return [''.join(shared), ''.join(unique_to_word1), ''.join(unique_to_word2)]