
def superlists(l1, l2):
    # Convert both lists to sets
    set_a = set(l1)
    set_b = set(l2)
    
    # Check if set_a contains all elements of set_b
    return set_b.issubset(set_a)