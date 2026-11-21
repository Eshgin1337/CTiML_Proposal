def f(a: str, b: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> f('', 'a')
    0
    >>> f('aaa', 'a')
    3
    >>> f('aaaa', 'aa')
    3
    """
    times = 0

    for i in range(len(a) - len(b) + 1):
        if a[i:i+len(b)] == b:
            times += 1

    return times
