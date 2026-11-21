def f(a: list):
    """Return only positive numbers in the list.
    >>> f([-1, 2, -4, 5, 6])
    [2, 5, 6]
    >>> f([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    [5, 3, 2, 3, 9, 123, 1]
    """
    return [e for e in a if e > 0]
