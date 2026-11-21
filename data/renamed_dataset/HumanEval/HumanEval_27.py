def f(a: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> f('Hello')
    'hELLO'
    """
    return a.swapcase()
