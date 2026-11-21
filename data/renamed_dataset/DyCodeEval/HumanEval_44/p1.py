def f(a: int, b: int):
    """
    A delivery fleet management system needs to convert the current count of active delivery vehicles in each zone to a different numerical representation for legacy system compatibility. Given the number of active vehicles in decimal format and the required base format used by the legacy system, convert the vehicle count to the specified base format. The legacy system only works with base numbers less than 10 for simplified radio communication between dispatch centers. Return the converted vehicle count as a string representation that can be transmitted across the fleet management network.
    
    >>>f(8, 3)
    '22'
    >>>f(8, 2)
    '1000'
    >>>f(7, 2)
    '111'
    """
    ret = ""
    while a > 0:
        ret = str(a % b) + ret
        a //= b
    return ret
