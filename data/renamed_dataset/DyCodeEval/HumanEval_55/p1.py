def f(a: int):
    """
    In a bank's fraud detection system, determine the expected number of potential fraud patterns for the nth transaction cycle, where each cycle's pattern count is the sum of patterns from the two preceding cycles, starting with 1 pattern in each of the first two cycles. Calculate this value for any given cycle depth a to establish the fraud detection threshold.
    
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
