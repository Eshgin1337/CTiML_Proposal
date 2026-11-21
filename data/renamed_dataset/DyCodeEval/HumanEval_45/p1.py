def f(a, b):
    """
    Calculate the total service coverage area for a delivery fleet operating in a triangular zone, where one side of the zone follows a main route of length 'a' kilometers, and the perpendicular distance from this route to the furthest delivery point is 'h' kilometers. The service coverage area will help determine the optimal number of delivery vehicles needed to efficiently serve all customers in this triangular region.
    
    >>>f(5, 3)
    7.5
    """
    return a * b / 2.0
