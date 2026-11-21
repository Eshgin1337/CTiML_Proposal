def f(a: list):
    """
    Given a sequence of student assessment scores from periodic evaluations in a subject, determine if the student's performance is showing a consistently improving (scores only increasing) or consistently declining (scores only decreasing) trend. Return True if the scores follow either of these patterns, and False otherwise.
    
    >>>f([1, 2, 4, 20])
    True
    >>>f([1, 20, 4, 10])
    False
    >>>f([4, 1, 0, -10])
    True
    """
    if a == sorted(a) or a == sorted(a, reverse=True):
        return True
    return False
