def twist_sequence(arr: list[int], k: int) -> list[int]:
    k = k % len(arr) if arr else 0
    return arr[-k:] + arr[:-k]
