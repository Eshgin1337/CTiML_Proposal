def f(a: str) -> int:
    """
    Develop a feature for an automated grading system that determines the number of unique letters used in a student's written response, helping assess vocabulary diversity regardless of letter case.
    
    >>>f('xyzXYZ')
    3
    >>>f('Jerry')
    4
    """
    return len(set(a.lower()))
