def check_brackets(expression: str) -> bool:
    brackets_map={")":"(","]":"[","}":"{"}
    stack=[]
    for char_value in expression:
        if char_value in "([{":
            stack.append(char_value)
        elif char_value in ")]}":
            if not stack or stack.pop()!=brackets_map[char_value]:
                return False
    return not stack
