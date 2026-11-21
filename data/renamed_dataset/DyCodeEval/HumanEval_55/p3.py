def f(a: int):
    """
    Given historical emergency room data where each time period's predicted wait time is calculated as the sum of the two preceding periods' wait times, determine the expected wait time for the a-th time period from now. The pattern starts with baseline measurements from the two most recent periods, and each subsequent period's wait time follows this additive pattern to account for the cumulative effect of patient flow.
    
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
