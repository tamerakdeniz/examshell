def anagram(s1: str, s2: str) -> bool:
    return sorted(s1.lower().replace(' ', '')) == sorted(s2.lower().replace(' ', ''))
