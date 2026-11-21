def f(a):
    """
    f is a function that takes string and returns string without vowels.
    >>> f('')
    ''
    >>> f("abcdef\nghijklm")
    'bcdf\nghjklm'
    >>> f('abcdef')
    'bcdf'
    >>> f('aaaaa')
    ''
    >>> f('aaBAA')
    'B'
    >>> f('zbcd')
    'zbcd'
    """
    return "".join([s for s in a if s.lower() not in ["a", "e", "i", "o", "u"]])
