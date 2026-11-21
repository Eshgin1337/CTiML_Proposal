def f(a: list):
    """
    Determine if a student's academic performance scores are showing a consistent upward improvement or downward decline over time. Given a sequence of performance metrics (such as quiz grades, attendance rates, or homework completion percentages), return True if the scores are either steadily increasing or steadily decreasing, and False otherwise. This analysis will help identify clear patterns in student progress and enable timely academic interventions.
    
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
