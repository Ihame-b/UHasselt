##Write Python code to count how many words are in a string.
sentence = "Data science is fun and powerful!"

# Split by spaces to create list of words
words = sentence.split()

# Count words
count = len(words)

print("Word count:", count)