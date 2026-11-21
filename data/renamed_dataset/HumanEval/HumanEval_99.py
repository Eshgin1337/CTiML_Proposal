def f(a):
    '''
    Create a function that takes a value (string) representing a number
    and returns the closest integer to it. If the number is equidistant
    from two integers, round it away from zero.

    Examples
    >>> f("10")
    10
    >>> f("15.3")
    15

    Note:
    Rounding away from zero means that if the given number is equidistant
    from two integers, the one you should return is the one that is the
    farthest from zero. For example f("14.5") should
    return 15 and f("-14.5") should return -15.
    '''
    from math import floor, ceil

    if a.count('.') == 1:
        # remove trailing zeros
        while (a[-1] == '0'):
            a = a[:-1]

    num = float(a)
    if a[-2:] == '.5':
        if num > 0:
            res = ceil(num)
        else:
            res = floor(num)
    elif len(a) > 0:
        res = int(round(num))
    else:
        res = 0

    return res

