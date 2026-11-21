def f(a):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    f([5, 8, 7, 1]) ==> 12
    f([3, 3, 3, 3, 3]) ==> 9
    f([30, 13, 24, 321]) ==>0
    """
    return sum([x for idx, x in enumerate(a) if idx%2==0 and x%2==1])
