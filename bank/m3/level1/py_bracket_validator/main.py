def bracket_validator(s: str) -> bool:
    stack = []
    for c in s:
        if c in '([{':
            stack.append(c)
        elif c in ')]}' and (not stack or stack.pop() != dict(zip(')]}', '([{'))[c]):
            return False
    return not stack
