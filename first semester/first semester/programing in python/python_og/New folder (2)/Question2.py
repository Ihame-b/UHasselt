def reach_goal(distance, rolls):

    location = 0
    for i, roll in enumerate(rolls):
        location = location + roll
        if location == distance:
            return i + 1
        elif location > distance:
            location = distance - (location - distance)

    return -1
