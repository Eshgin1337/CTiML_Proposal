def f(a, b, c):
    """
    As a fleet manager, you need to validate and calculate the coverage area of triangular delivery zones formed by connecting a delivery hub with two destination points. Given three route segments measured in kilometers - the distance from hub to first destination (a), first to second destination (b), and second destination back to hub (c) - determine if these segments can form a valid delivery zone. A valid delivery zone exists when the sum of any two route segments exceeds the length of the remaining segment. If valid, calculate and return the area of the delivery zone in square kilometers rounded to 2 decimal places. If the route segments cannot form a valid delivery zone, return -1 to indicate an invalid configuration.
    

    """
    if a + b <= c or a + c <= b or b + c <= a:
        return -1 
    s = (a + b + c)/2    
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    area = round(area, 2)
    return area
