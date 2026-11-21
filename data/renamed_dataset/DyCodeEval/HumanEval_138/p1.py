def f(a):
    """
    Determine if a semester's total assignment count can be divided into exactly four grading periods where each period must have an even number of assignments.
    

    """
    return a%2 == 0 and a >= 8
