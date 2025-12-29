
def is_ordered(l):
    # Compare each element with the next one
    for i in range(len(l) - 1):
        if l[i] > l[i + 1]:
            return False
    return True
