def f(a):
    """
    Design a grading function for an adaptive learning platform that converts decimal performance scores into whole-number achievement levels. The function should accept a student's raw performance score as a string (such as "14.5") and determine the most appropriate achievement level by rounding to the nearest whole number. When a student's score falls exactly halfway between two achievement levels, the system should assign the higher level for positive scores and the lower level for negative scores to maintain consistent progression standards. This rounding approach ensures that students are placed in the most suitable difficulty tier while maintaining fair assessment practices. For example, a score of "14.5" would round to achievement level 15, while a score of "-14.5" would round to level -15. The function must handle both positive and negative decimal scores, as students may receive adjustment factors that result in scores below zero.
    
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

