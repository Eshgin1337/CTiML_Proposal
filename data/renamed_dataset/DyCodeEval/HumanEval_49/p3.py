def f(a: int, b: int):
    """
    Given the number of days ahead (a) for patient admission forecasting and the total available hospital beds (b), calculate the projected bed occupancy rate based on an exponential growth pattern of 2^a, ensuring the result stays within the hospital's actual bed capacity through modulo b. The calculation must account for potential numeric overflow while providing accurate bed occupancy projections for resource planning.
    
    >>>f(3, 5)
    3
    >>>f(1101, 101)
    2
    >>>f(0, 101)
    1
    >>>f(3, 11)
    8
    >>>f(100, 101)
    1
    """
    ret = 1
    for i in range(a):
        ret = (2 * ret) % b
    return ret
