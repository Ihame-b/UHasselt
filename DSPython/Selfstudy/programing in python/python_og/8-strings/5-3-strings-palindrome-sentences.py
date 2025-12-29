def is_palindrome_sentence(sentence):
    pass
def is_palindrome_sentence(sentence):
    # Remove non-alphabetic characters and convert to lowercase
    cleaned_sentence = ''.join(char.lower() for char in sentence if char.isalpha())
    
    # Check if the cleaned sentence is equal to its reverse
    return cleaned_sentence == cleaned_sentence[::-1]