def f(a, b):
    """
    Calculate the total serviceable area of a triangular delivery zone given the length of one boundary segment and the perpendicular distance from that boundary to the zone's furthest point, to determine optimal delivery coverage capacity. The delivery zone forms a triangle where the boundary segment serves as the base and the perpendicular distance represents the height from base to apex.
    
    >>>f(5, 3)
    7.5
    """
    return a * b / 2.0
