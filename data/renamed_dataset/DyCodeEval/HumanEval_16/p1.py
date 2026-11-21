def f(a: str) -> int:
    """
    Determine the number of unique characters (case-insensitive) in a social media post to identify potential spam or harmful content patterns.
    
    >>>f('xyzXYZ')
    3
    >>>f('Jerry')
    4
    """
    return len(set(a.lower()))
