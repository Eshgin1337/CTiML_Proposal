def f(a, b):
    """
    In an automated grading system, you need to identify the highest even-numbered score within a specified grade range to establish grading benchmarks. Given two scores a and b representing the lower and upper boundaries of a grade range, develop a function that returns the largest even score that falls within this range (inclusive). If no even scores exist within the given range, the function should return -1 to indicate no valid benchmark can be established.
    

    """
    if a > b:
        return -1
    if b % 2 == 0:
        return b
    if a == b:
        return -1
    return b - 1
