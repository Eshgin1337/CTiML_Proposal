def f(a):
    """
    Determine if a proposed bus route segment containing a stops can be optimally divided into equal sub-segments without leaving any stops isolated, where an indivisible segment length indicates ideal passenger distribution. Return true if the segment length is optimal (prime), and false if it can be further subdivided.
    
    >>>f(6)
    False
    >>>f(101)
    True
    >>>f(11)
    True
    >>>f(13441)
    True
    >>>f(61)
    True
    >>>f(4)
    False
    >>>f(1)
    False
    """
    if a < 2:
        return False
    for k in range(2, a - 1):
        if a % k == 0:
            return False
    return True
