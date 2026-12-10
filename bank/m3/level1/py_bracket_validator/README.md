# py_bracket_validator

## Subject

Write a function that checks if the brackets in a string are valid.

A string is valid if every opening bracket has a matching closing bracket
in the correct order.

Allowed brackets: (), [], {}

Expected files: `py_bracket_validator.py`

```python
def bracket_validator(s: str) -> bool:
```

## Examples

```python
bracket_validator("()")  # True
bracket_validator("()[]{}")  # True
bracket_validator("(]")  # False
bracket_validator("([)]")  # False
bracket_validator("{[]}")  # True
bracket_validator("hello(world)")  # True
bracket_validator("((())")  # False
bracket_validator("")  # True
```

Source: https://rank03.42exam.net/ (2026-12-03).
