def f(a, b):
    """
    In a nationwide delivery network, distribution hubs are arranged in a fixed sequence from West to East: Seattle, Denver, Chicago, Cleveland, Boston, Atlanta, Miami, and Houston. Write a function that accepts two hub names as strings hub1 and hub2, representing a route segment's start and end points. The function should return a tuple containing all distribution hubs that fall geographically between hub1 and hub2 in West-to-East order. Return an empty tuple if either hub1 or hub2 are not valid hub names in the network. For route planning purposes, only the intermediate hubs between the start and end points should be included in the result, maintaining their West-to-East sequence.
    

    """
    planet_names = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")
    if a not in planet_names or b not in planet_names or a == b:
        return ()
    planet1_index = planet_names.index(a)
    planet2_index = planet_names.index(b)
    if planet1_index < planet2_index:
        return (planet_names[planet1_index + 1: planet2_index])
    else:
        return (planet_names[planet2_index + 1 : planet1_index])
