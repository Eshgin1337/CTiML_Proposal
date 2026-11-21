def f(a):
    """
    As a fleet manager, you need to allocate delivery vehicles across different zones in a city, starting from the central district outward. Given the number of zones (a), you must determine the number of vehicles needed for each zone following a specific pattern. The central zone (Zone 1) requires a vehicles. For subsequent zones, if the previous zone's vehicle count was odd, the next zone needs the next odd number of vehicles; if it was even, the next zone needs the next even number of vehicles. This pattern ensures optimal coverage based on each zone's population density and service requirements. Calculate and return the number of vehicles needed for each zone, where the result shows vehicle requirements from the central zone outward. This allocation strategy helps maintain consistent service quality while accounting for varying population densities across the city's expanding zones.
    
    >>>f(3)
    [3, 5, 7]
    """
    return [a + 2*i for i in range(a)]
