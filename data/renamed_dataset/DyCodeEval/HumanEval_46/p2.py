def f(a: int):
    """
    In a delivery fleet management system, route optimization depends on analyzing patterns of combined traffic and weather conditions across consecutive time intervals. The system follows a specialized prediction model where the complexity score for any future interval is calculated as the sum of scores from the four preceding intervals, with initial values set as: interval 0 = 0, interval 1 = 0, interval 2 = 2, and interval 3 = 0. Given a target future interval a, develop an efficient algorithm to calculate its complexity score without using recursion, which will help determine the optimal routing strategy for that specific time period.
    
    >>>f(5)
    4
    >>>f(6)
    8
    >>>f(7)
    14
    """
    results = [0, 0, 2, 0]
    if a < 4:
        return results[a]

    for _ in range(4, a + 1):
        results.append(results[-1] + results[-2] + results[-3] + results[-4])
        results.pop(0)

    return results[-1]
