def string_sequence(n: int) -> str:
    """ Return a greatest common divisor of two integers a and b
    >>> greatest_common_divisor(3, 5)
    1
    >>> greatest_common_divisor(25, 15)
    5
    """
    return ' '.join([str(x) for x in range(n + 1)])
