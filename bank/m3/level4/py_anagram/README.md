# py_anagram

## Subject

Write a function that checks if two strings are anagrams.
They must contain exactly the same letters with the same quantity,
ignoring case and spaces.

Expected files: `py_anagram.py`

```python
def anagram(s1: str, s2: str) -> bool:
```

## Examples

```python
anagram("listen", "silent")  # True
anagram("Triangle", "Integral")  # True
anagram("Dormitory", "Dirty Room")  # True
anagram("hello", "world")  # False
anagram("", "")  # True
anagram("abc", "abcc")  # False
```

Source: https://rank03.42exam.net/ (2026-12-03).
