def f(a: int):
    """
    In an adaptive learning system, a student's mastery score at each progression level is determined by combining their performance from their three most recent levels. Starting with initial orientation levels 0 and 1 having baseline scores of 0, and level 2 having a score of 1, each subsequent level's mastery score is calculated as the sum of scores from the three preceding levels. Given a target progression level a, determine the expected mastery score a student should achieve at that level.
    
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
