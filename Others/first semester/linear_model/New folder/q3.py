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


def contained_in(x1, y1, w1, h1, x2, y2, w2, h2):

    # Calculate right and top edges for both rectangles
    right1 = x1 + w1
    top1 = y1 + h1
    right2 = x2 + w2
    top2 = y2 + h2

    # First rectangle is contained if:
    # 1. Its left edge (x1) is right of or equal to second's left edge (x2)
    # 2. Its right edge (right1) is left of or equal to second's right edge \
    # (right2)
    # 3. Its bottom edge (y1) is above or equal to second's bottom edge (y2)
    # 4. Its top edge (top1) is below or equal to second's top edge (top2)
    return x1 >= x2 and right1 <= right2 and y1 >= y2 and top1 <= top2
