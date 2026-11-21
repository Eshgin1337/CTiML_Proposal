def f(a: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto a inclusive.
    >>> f(0)
    '0'
    >>> f(5)
    '0 1 2 3 4 5'
    """
    return ' '.join([str(x) for x in range(a + 1)])
