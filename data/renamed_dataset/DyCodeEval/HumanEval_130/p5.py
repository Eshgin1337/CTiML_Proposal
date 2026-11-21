def f(a):
    """
    In a modern delivery fleet management system, traffic congestion patterns follow a unique three-interval prediction model. The system predicts congestion levels where the first interval starts with a base congestion value of 3, and subsequent intervals follow specific rules. For even-numbered intervals, the congestion level is calculated as 1 plus half the interval number. For odd-numbered intervals, the congestion level combines the values from the previous two intervals plus the next interval. This pattern helps dispatch managers forecast route congestion for delivery planning. Given a number of time intervals a, create a sequence of congestion level predictions for a+1 intervals to optimize delivery schedules. For example, if a=3, the sequence would show congestion levels [1, 3, 2, 8], representing the progression of traffic patterns across four intervals.
    

    """
    if a == 0:
        return [1]
    my_tri = [1, 3]
    for i in range(2, a + 1):
        if i % 2 == 0:
            my_tri.append(i / 2 + 1)
        else:
            my_tri.append(my_tri[i - 1] + my_tri[i - 2] + (i + 3) / 2)
    return my_tri
