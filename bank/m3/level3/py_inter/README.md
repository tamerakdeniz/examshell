# py_inter

## Subject

Write a function that returns a string with the characters that appear
in both strings, without repetitions. Characters are added in the order
they appear in the first string.

Expected files: `py_inter.py`

```python
def inter(s1: str, s2: str) -> str:
```

## Examples

```python
inter("hello", "world")  # "lo"
inter("banana", "band")  # "ban"
inter("abcabc", "bc")  # "bc"
inter("abc", "xyz")  # ""
inter("", "abc")  # ""
```

Source: https://rank03.42exam.net/ (2026-12-03).
