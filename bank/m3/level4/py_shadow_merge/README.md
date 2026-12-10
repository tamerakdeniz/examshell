# py_shadow_merge

## Subject

Write a function that merges two sorted lists into one sorted list.

Expected files: `py_shadow_merge.py`

```python
def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
```

## Examples

```python
shadow_merge([1,3,5], [2,4,6])  # [1,2,3,4,5,6]
shadow_merge([1,2,3], [4,5,6])  # [1,2,3,4,5,6]
shadow_merge([1], [2,3,4])  # [1,2,3,4]
shadow_merge([], [1,2,3])  # [1,2,3]
shadow_merge([1,1,2], [1,3,3])  # [1,1,1,2,3,3]
```

Source: https://rank03.42exam.net/ (2026-12-03).
