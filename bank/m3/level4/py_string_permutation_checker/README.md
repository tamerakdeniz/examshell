# py_string_permutation_checker

## Subject

Write a function that determines if two strings are permutations of each other.
Case sensitive. Whitespace and punctuation count as regular characters.
Empty strings are permutations of each other.

Expected files: `py_string_permutation_checker.py`

```python
def string_permutation_checker(s1: str, s2: str) -> bool:
```

## Examples

```python
string_permutation_checker("abc", "bca")  # True
string_permutation_checker("abc", "def")  # False
string_permutation_checker("listen", "silent")  # True
string_permutation_checker("hello", "bello")  # False
string_permutation_checker("", "")  # True
string_permutation_checker("a", "")  # False
string_permutation_checker("Abc", "abc")  # False
string_permutation_checker("a gentleman","elegant man")  # True
```

Source: https://rank03.42exam.net/ (2026-12-03).
