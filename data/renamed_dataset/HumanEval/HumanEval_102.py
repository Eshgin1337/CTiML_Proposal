def f(a, b):
    """This function takes two positive numbers a and b and returns the
    biggest even integer number that is in the range [a, b] inclusive. If 
    there's no such number, then the function should return -1.

    For example:
    f(12, 15) = 14
    f(13, 12) = -1
    """
    if a > b:
        return -1
    if b % 2 == 0:
        return b
    if a == b:
        return -1
    return b - 1
