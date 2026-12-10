def pattern_tracker(text: str) -> int:
    return sum(a in '012345678' and ord(b) == ord(a) + 1 for a, b in zip(text, text[1:]))
