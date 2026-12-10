def whisper_cipher(text: str, shift: int) -> str:
    result = ''
    for c in text:
        base = ord('A') if 'A' <= c <= 'Z' else ord('a')
        result += chr((ord(c) - base + shift) % 26 + base) if c.isascii() and c.isalpha() else c
    return result
