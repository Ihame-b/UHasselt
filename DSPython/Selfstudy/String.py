##Reverse a string manually (no slicing allowed).

def reverse_string(s):
    # Build reversed string character-by-character
    rev = ""
    for ch in s:
        rev = ch + rev    # prepend each character
    return rev

print(reverse_string("datascience"))


##Count vowels in a string (case-insensitive, no imports).

def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"  # allowed since it's just a string
    for ch in s:
        if ch in vowels:
            count += 1
    return count

print(count_vowels("Statistics"))


## Remove duplicate characters but keep order.
def remove_duplicates(s):
    seen = ""
    output = ""
    for ch in s:
        if ch not in seen:
            seen += ch
            output += ch
    return output

print(remove_duplicates("banana"))

## Manually check if a string is a palindrome.
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome("level"))

## Find the first non-repeating character.
def first_unique(s):
    for ch in s:
        # check if char appears exactly once
        count = 0
        for c in s:
            if c == ch:
                count += 1
        if count == 1:
            return ch
    return None

print(first_unique("statistics"))