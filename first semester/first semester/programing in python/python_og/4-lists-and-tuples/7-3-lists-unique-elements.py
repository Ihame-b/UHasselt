
def is_unique(l):
    # Convert string to list if input is a string
    if isinstance(l, str):
        l = list(l)
        
    # Use set to remove duplicates and compare lengths
    return len(set(l)) == len(l)
