##Write a program that counts the frequency of each character in a string.
text = "datascience"

# Empty dictionary for frequency counts
freq = {}

for char in text:
    if char not in freq:
        freq[char] = 1     # First time we see this character
    else:
        freq[char] += 1     # Add to existing count

print(freq)