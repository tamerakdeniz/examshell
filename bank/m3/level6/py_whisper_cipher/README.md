# py_whisper_cipher

## Subject

Write a function that creates a Caesar cipher by shifting letters in a
string by a given amount.
Non-alphabetic characters should remain unchanged.
The shift can be negative (shift left).

Expected files: `py_whisper_cipher.py`

```python
def whisper_cipher(text: str, shift: int) -> str:
```

## Examples

```python
whisper_cipher("hello", 3)  # "khoor"
whisper_cipher("Hello World!", 1)  # "Ifmmp Xpsme!"
whisper_cipher("xyz", 3)  # "abc"
whisper_cipher("ABC123def", 5)  # "FGH123ijk"
whisper_cipher("", 10)  # ""
whisper_cipher("abc", -3)  # "xyz"
```

Source: https://rank03.42exam.net/ (2026-12-03).
