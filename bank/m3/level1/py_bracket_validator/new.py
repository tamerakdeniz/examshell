def bracket_validator(text):
    stack = []
    for char in text:
        if char in '([{':
            stack.append(char)
        elif char in ')]}' and (not stack or stack.pop() != dict(zip(')]}', '([{'))[char]):
            return False
    return not stack