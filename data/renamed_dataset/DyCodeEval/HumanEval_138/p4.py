def f(a):
    """
    Determine if a vehicle's total maintenance requirement of a weeks can be distributed into exactly 4 even-interval service points, where each service interval must be a positive even number of weeks.
    

    """
    return a%2 == 0 and a >= 8
