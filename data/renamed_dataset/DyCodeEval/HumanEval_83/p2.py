def f(a):
    """
    In an adaptive math learning module, determine how many valid practice numbers can be generated that either begin or end with 1, given that the numbers must have exactly a digits, where a represents the current difficulty level. This count will help the system generate an appropriate pool of practice problems that match the student's progress level.
    

    """
    if a == 1: return 1
    return 18 * (10 ** (a - 2))
