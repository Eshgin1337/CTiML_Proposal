def sum_squares(lst):
    """Given a positive integer n, return the product of the odd digits.
    Return 0 if all digits are even.
    For example:
    digits(1)  == 1
    digits(4)  == 0
    digits(235) == 15
    """
    import math
    squared = 0
    for i in lst:
        squared += math.ceil(i)**2
    return squared
