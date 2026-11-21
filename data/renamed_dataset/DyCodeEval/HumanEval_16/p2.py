def f(a: str) -> int:
    """
    Develop a feature for an automated writing assessment system that determines the number of unique letters used in a student's submitted text, ignoring case sensitivity, to evaluate their character variety usage.
    
    >>>f('xyzXYZ')
    3
    >>>f('Jerry')
    4
    """
    return len(set(a.lower()))
