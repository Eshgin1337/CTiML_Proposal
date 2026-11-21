def f(a: list):
    """
    f takes a list of integers as an input.
    it returns True if there are three distinct elements in the list that
    sum to zero, and False otherwise.

    >>> f([1, 3, 5, 0])
    False
    >>> f([1, 3, -2, 1])
    True
    >>> f([1, 2, 3, 7])
    False
    >>> f([2, 4, -5, 3, 9, 7])
    True
    >>> f([1])
    False
    """
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            for k in range(j + 1, len(a)):
                if a[i] + a[j] + a[k] == 0:
                    return True
    return False
