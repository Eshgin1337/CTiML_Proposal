def f(a: str) -> int:
    """ Given a string, find out how many distinct characters (regardless of case) does it consist of
    >>> f('xyzXYZ')
    3
    >>> f('Jerry')
    4
    """
    return len(set(a.lower()))
