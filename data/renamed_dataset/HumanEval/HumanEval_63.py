def f(a: int):
    """The FibFib number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    f(0) == 0
    f(1) == 0
    f(2) == 1
    f(a) == f(a-1) + f(a-2) + f(a-3).
    Please write a function to efficiently compute the a-th element of the f number sequence.
    >>> f(1)
    0
    >>> f(5)
    4
    >>> f(8)
    24
    """
    if a == 0:
        return 0
    if a == 1:
        return 0
    if a == 2:
        return 1
    return f(a - 1) + f(a - 2) + f(a - 3)
