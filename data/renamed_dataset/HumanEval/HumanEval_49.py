def f(a: int, b: int):
    """Return 2^a modulo b (be aware of numerics).
    >>> f(3, 5)
    3
    >>> f(1101, 101)
    2
    >>> f(0, 101)
    1
    >>> f(3, 11)
    8
    >>> f(100, 101)
    1
    """
    ret = 1
    for i in range(a):
        ret = (2 * ret) % b
    return ret
