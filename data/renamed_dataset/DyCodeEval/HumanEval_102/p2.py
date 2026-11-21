def f(a, b):
    """
    In an adaptive learning platform, you need to determine the highest even-numbered difficulty level that falls within a student's performance range, where the range is defined by their minimum acceptable score and maximum achievable score. Given a student's performance range boundaries as whole numbers, return the largest even difficulty level within that range (inclusive). If no even difficulty level exists within the range, return -1 to indicate the need for range adjustment.
    

    """
    if a > b:
        return -1
    if b % 2 == 0:
        return b
    if a == b:
        return -1
    return b - 1
