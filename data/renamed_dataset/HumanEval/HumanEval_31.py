def f(a):
    """Return true if a given number is prime, and false otherwise.
    >>> f(6)
    False
    >>> f(101)
    True
    >>> f(11)
    True
    >>> f(13441)
    True
    >>> f(61)
    True
    >>> f(4)
    False
    >>> f(1)
    False
    """
    if a < 2:
        return False
    for k in range(2, a - 1):
        if a % k == 0:
            return False
    return True
