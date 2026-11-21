def f(a: str, b: str):
    """
    Check if two words have the same characters.
    >>> f('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> f('abcd', 'dddddddabc')
    True
    >>> f('dddddddabc', 'abcd')
    True
    >>> f('eabcd', 'dddddddabc')
    False
    >>> f('abcd', 'dddddddabce')
    False
    >>> f('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
    return set(a) == set(b)
