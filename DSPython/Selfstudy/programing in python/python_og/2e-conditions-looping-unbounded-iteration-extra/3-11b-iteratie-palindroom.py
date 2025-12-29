# write your code here

'''
This program checks if a given string is a palindrome.
A palindrome reads the same forwards and backwards.
We use a for loop to check characters from both ends
without creating a reversed string.
'''

def is_palindrome(s):
    # Get the length of string
    length = len(s)
    
    '''
    Loop through first half of string
    Compare each character with its corresponding character
    from the end of the string
    '''
    for i in range(length // 2):
        # If characters don't match, it's not a palindrome
        if s[i] != s[length - 1 - i]:
            return False
    
    # If we made it through the loop, it's a palindrome
    return True

# Read input string
text = input()

# Check if it's a palindrome and print appropriate message
if is_palindrome(text):
    print(f"{text} is a palindrome")
else:
    print(f"{text} is not a palindrome")