def f(a: int, b: int):
    """Change numerical base of input number a to b.
    return string representation after the conversion.
    base numbers are less than 10.
    >>> f(8, 3)
    '22'
    >>> f(8, 2)
    '1000'
    >>> f(7, 2)
    '111'
    """
    ret = ""
    while a > 0:
        ret = str(a % b) + ret
        a //= b
    return ret
