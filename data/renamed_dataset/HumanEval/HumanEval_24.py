def f(a: int) -> int:
    """ For a given number a, find the largest number that divides a evenly, smaller than a
    >>> f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
