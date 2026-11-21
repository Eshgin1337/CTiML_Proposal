def f(a: int):
    """
    In an adaptive learning system, a student's Growth Score at each milestone is calculated based on their performance pattern across consecutive assessment periods. The Growth Score for the first two milestones is 0, and for the third milestone is 1. For any subsequent milestone a, the Growth Score is determined by summing the scores from the three immediately preceding milestones. Write a function to calculate a student's Growth Score at any given milestone a to help determine their next learning objectives.
    
    >>>f(1)
    0
    >>>f(5)
    4
    >>>f(8)
    24
    """
    if a == 0:
        return 0
    if a == 1:
        return 0
    if a == 2:
        return 1
    return f(a - 1) + f(a - 2) + f(a - 3)
