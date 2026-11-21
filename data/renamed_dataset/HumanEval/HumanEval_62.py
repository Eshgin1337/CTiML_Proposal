def f(a: list):
    """ a represent coefficients of a polynomial.
    a[0] + a[1] * x + a[2] * x^2 + ....
     Return derivative of this polynomial in the same form.
    >>> f([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> f([1, 2, 3])
    [2, 6]
    """
    return [(i * x) for i, x in enumerate(a)][1:]
