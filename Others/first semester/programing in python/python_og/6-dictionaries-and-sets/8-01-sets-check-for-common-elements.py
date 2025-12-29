def common_elements(l1, l2):
    pass
def common_elements(l1, l2):
    # Convert lists to sets
    set1 = set(l1)
    set2 = set(l2)
    
    # Find the intersection of both sets
    common = set1 & set2
    
    # If there's any common element, return the set of common elements, otherwise return False
    return common if common else False