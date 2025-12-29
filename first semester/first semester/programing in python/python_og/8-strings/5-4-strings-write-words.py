# write your code here

# Reading input string
input_string = input()

# Initialize an empty word string and a flag to indicate if we're inside a word
word = ''
in_word = False

# Loop through each character in the input string
for char in input_string:
    '''    Check if the character is a letter (to build a word).'''
    if char.isalpha():  
        word += char
        in_word = True
    else:
        '''    If the character is not a letter and we are inside a word, print the word and its length.'''
        if in_word:
            print(word, len(word))
            word = ''  # Reset word to start a new one
            in_word = False

# If the last character in the string is part of a word, print it
if in_word:
    print(word, len(word))
