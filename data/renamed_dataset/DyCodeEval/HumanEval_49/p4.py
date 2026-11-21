def f(a: int, b: int):
    """
    Calculate the risk score for a loan application where the base risk factor compounds a times over the loan term, but needs to be normalized using the bank's cryptographic modulus b to prevent overflow and maintain security compliance. The risk score is computed as 2^a mod b, where a is the number of compounding periods and b is the bank's security modulus parameter.
    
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
