# py_hidenp

## Subject

Write a function that checks if the string 'small' is a subsequence
of 'big'. A subsequence means all characters of 'small' appear in 'big'
in the same order, but not necessarily consecutively.
Function is case-sensitive.

Expected files: `py_hidenp.py`

```python
def hidenp(small: str, big: str) -> bool:
```

## Examples

```python
hidenp("abc", "a1b2c3")  # True
hidenp("ace", "abcde")  # True
hidenp("aec", "abcde")  # False
hidenp("", "abc")  # True
hidenp("abc", "ab")  # False
hidenp("aaaa", "aaa")  # False
hidenp("sing","subsequence testing")  # True
```

Source: https://rank03.42exam.net/ (2026-12-03).
