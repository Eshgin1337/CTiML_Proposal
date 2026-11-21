def f(a, b):
    """
    In a nationwide delivery network, distribution centers are arranged in a fixed sequence along the main logistics corridor: Miami, Atlanta, Nashville, Chicago, Denver, Phoenix, Seattle, and Anchorage. Write a function that takes two distribution center names as strings hub1 and hub2. The function should return a tuple containing all distribution centers that are located between hub1 and hub2 along the logistics corridor, sorted from south to north. The function should return an empty tuple if hub1 or hub2 are not valid distribution center names. The returned centers must maintain their sequential order based on their geographical position along the corridor, ensuring optimal route planning for the delivery fleet.
    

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
