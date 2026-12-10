def inter(s1: str, s2: str) -> str:
    return ''.join(c for c in dict.fromkeys(s1) if c in s2)
