def f(a: int):
    """Return a-th Fibonacci number.
    >>> f(10)
    55
    >>> f(1)
    1
    >>> f(8)
    21
    """
    if a == 0:
        return 0
    if a == 1:
        return 1
    return f(a - 1) + f(a - 2)
