# py_pattern_tracker

## Subject

Write a function that counts the number of valid consecutive digit pairs
in a string. A valid pair consists of two adjacent digits where the second
digit is exactly one greater than the first.
A 9 followed by a 0 is NOT a valid pair.

Expected files: `py_pattern_tracker.py`

```python
def pattern_tracker(text: str) -> int:
```

## Examples

```python
pattern_tracker("123")  # 2
pattern_tracker("12a34")  # 2
pattern_tracker("987654321")  # 0
pattern_tracker("01234567")  # 7
pattern_tracker("abc")  # 0
pattern_tracker("1a2b3c4")  # 0
pattern_tracker("112233")  # 2
```

Source: https://rank03.42exam.net/ (2026-12-03).
