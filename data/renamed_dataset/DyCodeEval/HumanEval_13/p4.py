def f(a: int, b: int) -> int:
    """
    Find the maximum number of equal-sized networking groups that can be formed from two separate career interest pools of a and b professionals, where each group must maintain representation from both career interests.
    
    >>>f(3, 5)
    1
    >>>f(25, 15)
    5
    """
    while b:
        a, b = b, a % b
    return a
