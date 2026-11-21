def f(a: int):
    """
    In a bank's fraud detection system, determine the complexity level of a suspicious transaction pattern by calculating the a-th value in the sequence where each value combines patterns from the two previous levels of analysis. The sequence starts with base patterns 0 and 1, and each subsequent pattern complexity is the sum of the two preceding pattern values.
    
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
