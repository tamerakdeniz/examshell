def whisper_cipher(text: str, shift: int) -> str:
    res = ''
    for char in text:
        alpha_start = ord('A') if 'A' <= char <= 'Z' else ord('a')
        res += chr((ord(char)-alpha_start+shift)%26 + alpha_start) if char.isascii() and char.isalpha() else char
    return res
