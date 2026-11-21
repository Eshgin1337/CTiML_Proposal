def f(a: int, b: int):
    """
    A delivery fleet management system needs to convert route identifiers between different software platforms to maintain consistent tracking. Given a route identifier number and the required numerical base system of the target platform (where the base is always less than 10), convert the route identifier to its equivalent representation in the specified base. The converted identifier must be returned as a string to ensure proper integration with the target system. This conversion is essential for real-time route optimization and cross-platform compatibility between different zones of the delivery network.
    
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
