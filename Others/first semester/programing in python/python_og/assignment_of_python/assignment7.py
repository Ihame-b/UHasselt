def check_brackets(expression: str) -> bool:

    brackets_map = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != brackets_map[char]:
                return False

    return len(stack) == 0
