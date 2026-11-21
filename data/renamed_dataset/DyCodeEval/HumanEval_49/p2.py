def f(a: int, b: int):
    """
    Given the number of possible delivery route combinations (a) for a fleet of vehicles, calculate the total number of unique route patterns by computing 2^a modulo b to optimize the route distribution system while keeping the computational values within manageable bounds. The solution must handle large values of a efficiently to accommodate extensive delivery networks.
    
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
