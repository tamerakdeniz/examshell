def string_sculptor(text: str) -> str:
    result, upper = '', False
    for c in text:
        result += (c.upper() if upper else c.lower()) if c.isalpha() else c
        upper ^= c.isalpha()
    return result
