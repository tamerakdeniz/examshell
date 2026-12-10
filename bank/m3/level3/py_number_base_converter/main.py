def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if (type(from_base) is not int or type(to_base) is not int
            or not 2 <= from_base <= 36 or not 2 <= to_base <= 36
            or not isinstance(number, str) or not number
            or any(c not in digits[:from_base] for c in number.upper())):
        return 'ERROR'
    n, result = int(number, from_base), ''
    while n:
        n, r = divmod(n, to_base)
        result = digits[r] + result
    return result or '0'
