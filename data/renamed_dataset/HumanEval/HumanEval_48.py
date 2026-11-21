def f(a: str):
    """
    Checks if given string is a palindrome
    >>> f('')
    True
    >>> f('aba')
    True
    >>> f('aaaaa')
    True
    >>> f('zbcd')
    False
    """
    for i in range(len(a)):
        if a[i] != a[len(a) - 1 - i]:
            return False
    return True
