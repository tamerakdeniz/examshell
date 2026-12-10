# py_twist_sequence

## Subject

Write a function that rotates an array to the right by k positions.
Rotating right by k means the last k elements move to the front.

Expected files: `py_twist_sequence.py`

```python
def twist_sequence(arr: list[int], k: int) -> list[int]:
```

## Examples

```python
twist_sequence([1,2,3,4,5], 2)  # [4,5,1,2,3]
twist_sequence([1,2,3], 1)  # [3,1,2]
twist_sequence([1,2,3,4], 0)  # [1,2,3,4]
twist_sequence([1,2,3], 5)  # [2,3,1]
twist_sequence([], 3)  # []
```

Source: https://rank03.42exam.net/ (2026-12-03).
