def f(a):
    """
    Given a positive integer a, return the count of the numbers of a-digit
    positive integers that start or end with 1.
    """
    if a == 1: return 1
    return 18 * (10 ** (a - 2))
