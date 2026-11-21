def f(a):
    """
    f takes a list of integers as an input.
    it returns True if there are two distinct elements in the list that
    sum to zero, and False otherwise.
    >>> f([1, 3, 5, 0])
    False
    >>> f([1, 3, -2, 1])
    False
    >>> f([1, 2, 3, 7])
    False
    >>> f([2, 4, -5, 3, 5, 7])
    True
    >>> f([1])
    False
    """
    for i, l1 in enumerate(a):
        for j in range(i + 1, len(a)):
            if l1 + a[j] == 0:
                return True
    return False
