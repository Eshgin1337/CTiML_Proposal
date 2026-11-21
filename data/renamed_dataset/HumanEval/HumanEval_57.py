def f(a: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> f([1, 2, 4, 20])
    True
    >>> f([1, 20, 4, 10])
    False
    >>> f([4, 1, 0, -10])
    True
    """
    if a == sorted(a) or a == sorted(a, reverse=True):
        return True
    return False
