def f(a):
    """
    Determine if a given learning concept at difficulty level a can be broken down into smaller learning units, returning false if it can be subdivided and true if it represents an atomic learning unit that should be taught as a single concept. The concept's difficulty level a is considered atomic (indivisible) if and only if it cannot be broken down into a product of two or more smaller difficulty levels, both greater than 1.
    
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
