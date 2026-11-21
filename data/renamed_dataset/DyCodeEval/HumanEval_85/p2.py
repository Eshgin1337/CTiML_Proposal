def f(a):
    """
    A transportation analytics system needs to calculate the total number of efficiently matched ride-share passengers during peak hours. Given a non-empty list of hourly passenger counts, where even numbers indicate optimal matching conditions, determine the sum of optimally matched passengers that occurred specifically during peak hours (represented by odd-indexed time slots). Peak hours are critical for urban congestion management, so only consider even passenger counts at odd-indexed hours in the calculation. The system uses this metric to evaluate the effectiveness of its matching algorithm during high-demand periods.
    

    """
    return sum([a[i] for i in range(1, len(a), 2) if a[i]%2 == 0])
