def f(a):
    """
    Given a predicted daily patient admission count, determine if it represents a "prime capacity day" where the total admissions cannot be evenly distributed across multiple hospital units without leaving gaps in capacity. A prime capacity day occurs when the predicted admission count can only be divided by 1 and itself, requiring special resource allocation strategies.
    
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
