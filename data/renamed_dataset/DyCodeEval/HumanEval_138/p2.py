def f(a):
    """
    Determine if a total number of passengers can be distributed across exactly 4 buses, where each bus must carry a positive even number of passengers to maintain balanced occupancy.
    

    """
    return a%2 == 0 and a >= 8
