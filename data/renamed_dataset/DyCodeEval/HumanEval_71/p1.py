def f(a, b, c):
    """
    As part of optimizing delivery routes, you need to calculate the coverage area of a triangular delivery zone formed by three delivery points. Given the distances in kilometers between three delivery points (a, b, and c), determine if these points form a valid delivery zone and calculate its area. A delivery zone is considered valid only when the sum of any two route distances is greater than the third route distance. If the delivery zone is valid, return its area rounded to 2 decimal points; otherwise, return -1 to indicate an invalid zone configuration.
    

    """
    if a + b <= c or a + c <= b or b + c <= a:
        return -1 
    s = (a + b + c)/2    
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    area = round(area, 2)
    return area
