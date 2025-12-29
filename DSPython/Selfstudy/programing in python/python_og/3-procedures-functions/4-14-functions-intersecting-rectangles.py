def does_intersect(x1, y1, w1, h1, x2, y2, w2, h2):
    # Calculate right and top edges for both rectangles
    right1 = x1 + w1
    top1 = y1 + h1
    right2 = x2 + w2
    top2 = y2 + h2
    
    # Check if one rectangle is entirely to the left of the other
    if right1 <= x2 or right2 <= x1:
        return False
    
    # Check if one rectangle is entirely below the other
    if top1 <= y2 or top2 <= y1:
        return False
    
    # If we get here, the rectangles must intersect
    return True
