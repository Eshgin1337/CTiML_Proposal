def f(a):
    """
    A smart parking system needs to calculate dynamic pricing adjustments for parking spaces based on historical demand patterns. The system uses a specialized pricing sequence where each new price point is influenced by the combined patterns of the previous three time periods. The initial price point starts at $3, and for even-numbered hours, the price is calculated as $1 plus half the hour number. For odd-numbered hours, the price is determined by combining the pricing values from the previous two hours plus the next hour. For instance, at hour 2, the price would be $2 (1 + 2/2), and at hour 3, the price would combine values from hours 2, 1, and 4, resulting in $8. Given a number of time slots a, develop a system that returns a list of parking prices for a+1 consecutive hours following this pattern to optimize parking space utilization.
    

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
