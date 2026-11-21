def f(a):
    """
    A healthcare clinic needs to analyze patient no-show risk factors across different demographic groups. Given a list of historical no-show probabilities for various patient segments, calculate the total risk score to help optimize appointment scheduling. For each demographic group's no-show probability, round up to the nearest whole percentage point first, then square that value, and finally sum all these squared values to get the final risk score. This risk score helps identify which combination of demographic factors contributes most significantly to appointment no-shows, allowing the clinic to implement targeted intervention strategies. The calculated score will be used to determine how many backup appointments should be scheduled and what level of reminder intensity is needed for each patient group. For example, if three demographic groups have no-show probabilities of 0.1, 0.2, and 0.3, their combined risk score would be 14, representing the sum of their squared ceiling values.
    

    """
    import math
    squared = 0
    for i in a:
        squared += math.ceil(i)**2
    return squared
