def f(a: list):
    """
    Given a list of passenger counts at bus stops along a route, create an optimized distribution plan where the passenger loads at major transit hubs (every third stop) are balanced by sorting their values, while maintaining original passenger counts at all other stops. The function should return a new list where only the passenger counts at major transit hubs (stops at positions divisible by 3) are sorted, leaving all other stop counts unchanged.
    
    >>>f([1, 2, 3])
    [1, 2, 3]
    >>>f([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    a = list(a)
    a[::3] = sorted(a[::3])
    return a
