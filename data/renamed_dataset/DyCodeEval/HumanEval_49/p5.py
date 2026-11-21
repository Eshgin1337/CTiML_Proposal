def f(a: int, b: int):
    """
    Given the number of consecutive suspicious transactions (a) detected in a banking system, calculate the fraud risk score as 2^a, but normalize it within the system's threshold limit b to prevent overflow while maintaining pattern accuracy. The normalized risk score must be computed as 2^a modulo b to fit within the bank's monitoring parameters.
    
    >>>f(3, 5)
    3
    >>>f(1101, 101)
    2
    >>>f(0, 101)
    1
    >>>f(3, 11)
    8
    >>>f(100, 101)
    1
    """
    ret = 1
    for i in range(a):
        ret = (2 * ret) % b
    return ret
