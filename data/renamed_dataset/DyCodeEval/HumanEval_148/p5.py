def f(a, b):
    """
    In a nationwide delivery network, distribution hubs are arranged in a fixed sequence based on their geographic locations from east to west: Boston, Chicago, Denver, El Paso, Houston, Las Vegas, Portland, and Seattle. Write a function that takes two hub names as strings hub1 and hub2, and returns a tuple containing all distribution hubs that are geographically located between hub1 and hub2, sorted from east to west. The function should return an empty tuple if either hub1 or hub2 are not valid hub names in the network. The returned hubs will be used to optimize multi-stop delivery routes between the starting and destination hubs.
    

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
