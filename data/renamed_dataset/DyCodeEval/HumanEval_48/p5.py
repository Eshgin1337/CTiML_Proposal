def f(a: str):
    """
    Develop a function for the learning management system that determines if a student's submitted answer in a language pattern recognition exercise reads the same forwards and backwards.
    
    >>>f('')
    True
    >>>f('aba')
    True
    >>>f('aaaaa')
    True
    >>>f('zbcd')
    False
    """
    for i in range(len(a)):
        if a[i] != a[len(a) - 1 - i]:
            return False
    return True
