def f(a):
    """
    Design a scoring system for an adaptive learning platform that determines a student's skill level by rounding their raw performance score. The system should take a student's raw score as a string input and convert it to the nearest integer difficulty level. When a student's score falls exactly between two difficulty levels, the system should assign the more challenging level (higher absolute value) to encourage growth. For example, a raw score of "14.5" should place the student at level 15, while a score of "-14.5" should result in level -15. This rounding mechanism ensures students are consistently challenged at appropriate difficulty levels while maintaining precise skill-based placement in the learning platform.
    
    >>>f("10")
    10
    >>>f("15.3")
    15
    """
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

