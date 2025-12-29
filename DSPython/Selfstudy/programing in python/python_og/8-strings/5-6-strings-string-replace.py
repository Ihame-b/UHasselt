def replace(pattern, replacement, corpus):
    pass
def replace(pattern, replacement, corpus):
    ''' Function to replace occurrences of `pattern` with `replacement` in `corpus`
    without using built-in string methods or loops '''

    # Base case: if corpus is shorter than pattern, nothing to replace
    if len(corpus) < len(pattern):
        return corpus
    
    # Recursive case: check if the start of the corpus matches the pattern
    if corpus[:len(pattern)] == pattern:
        return replacement + replace(pattern, replacement, corpus[len(pattern):])
    else:
        return corpus[0] + replace(pattern, replacement, corpus[1:])



