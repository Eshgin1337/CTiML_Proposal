def f(a: int):
    """
    In a credit card fraud detection system that analyzes historical transaction patterns, each new fraud pattern combines characteristics from the two immediately preceding patterns in the sequence. Given a position a in the pattern sequence, determine the total number of potential fraud indicators that would be present in the a-th pattern, following this cumulative pattern-building rule.
    
    >>>f(10)
    55
    >>>f(1)
    1
    >>>f(8)
    21
    """
    if a == 0:
        return 0
    if a == 1:
        return 1
    return f(a - 1) + f(a - 2)
