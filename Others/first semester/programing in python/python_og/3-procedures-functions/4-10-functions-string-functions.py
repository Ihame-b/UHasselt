def substring(s, frm, ln):
    pass

def find_pos(term, corpus):
    pass

def in_string(term, corpus):
    pass
'''
Custom string manipulation functions without using Python's built-in string methods.
Includes substring extraction, position finding, and substring checking.
'''

def substring(s, frm, ln):
    '''
    Extract a substring from position frm with length ln
    s: input string
    frm: starting index (0-based)
    ln: number of characters to include
    '''
    result = ''
    # Get length of input string by counting characters
    s_len = 0
    for _ in s:
        s_len += 1
    
    # Check if starting position is valid
    if frm >= s_len:
        return ''
    
    # Calculate actual length to extract
    actual_len = min(ln, s_len - frm)
    
    # Extract characters one by one
    for i in range(actual_len):
        result += s[frm + i]
    
    return result

def find_pos(term, corpus):
    '''
    Find first position of term in corpus
    Uses substring() to check each possible position
    Returns None if term not found
    '''
    # Get lengths by counting characters
    term_len = 0
    for _ in term:
        term_len += 1
    
    corpus_len = 0
    for _ in corpus:
        corpus_len += 1
    
    # Check each possible starting position
    for i in range(corpus_len - term_len + 1):
        # Extract substring of length term_len starting at position i
        current = substring(corpus, i, term_len)
        
        # Compare character by character
        match = True
        for j in range(term_len):
            if current[j] != term[j]:
                match = False
                break
        
        if match:
            return i
    
    return None

def in_string(term, corpus):
    '''
    Check if term exists in corpus
    Uses find_pos() to determine existence
    '''
    return find_pos(term, corpus) is not None