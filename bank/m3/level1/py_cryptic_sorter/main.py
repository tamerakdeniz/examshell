def cryptic_sorter(strings: list[str]) -> list[str]:
    result = []
    for s in strings:
        i = len(result)
        while i and (len(s), s.lower()) < (len(result[i - 1]), result[i - 1].lower()):
            i -= 1
        result.insert(i, s)
    return result
