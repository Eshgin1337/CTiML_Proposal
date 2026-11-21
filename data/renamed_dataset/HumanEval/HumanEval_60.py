def f(a: int):
    """sum_to_n is a function that sums numbers from 1 to a.
    >>> f(30)
    465
    >>> f(100)
    5050
    >>> f(5)
    15
    >>> f(10)
    55
    >>> f(1)
    1
    """
    return sum(range(a + 1))
