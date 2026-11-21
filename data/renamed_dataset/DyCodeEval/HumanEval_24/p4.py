def f(a: int) -> int:
    """
    Given a student's essay word count, determine the largest possible number of equal-length sections the essay could be divided into by finding the largest number smaller than the total word count that evenly divides it.
    
    >>>f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
