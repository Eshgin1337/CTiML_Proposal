def f(a, b, c):
    """
    Given the horizontal distance between two bus stops (a), the vertical distance due to city blocks (b), and the actual driving distance (c) between them, determine if the bus route segment forms a perfect right angle at the intersection. The transportation department needs this verification to optimize bus routes that follow the most efficient grid-like patterns in the city layout. Return True if the route segment forms a right angle at the intersection point, indicating an optimal grid-based path, and False if it deviates from a right-angled pattern. This calculation helps planners identify whether the current route follows the city's grid system efficiently or needs adjustment to better align with the street layout.
    

    """
    return a*a == b*b + c*c or b*b == a*a + c*c or c*c == a*a + b*b
