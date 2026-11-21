def f(a, b):
    '''
    There are eight planets in our solar system: the closerst to the Sun 
    is Mercury, the next one is Venus, then Earth, Mars, Jupiter, Saturn, 
    Uranus, Neptune.
    Write a function that takes two planet names as strings a and b. 
    The function should return a tuple containing all planets whose orbits are 
    located between the orbit of a and the orbit of b, sorted by 
    the proximity to the sun. 
    The function should return an empty tuple if a or b
    are not correct planet names. 
    Examples
    f("Jupiter", "Neptune") ==> ("Saturn", "Uranus")
    f("Earth", "Mercury") ==> ("Venus")
    f("Mercury", "Uranus") ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    '''
    planet_names = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")
    if a not in planet_names or b not in planet_names or a == b:
        return ()
    planet1_index = planet_names.index(a)
    planet2_index = planet_names.index(b)
    if planet1_index < planet2_index:
        return (planet_names[planet1_index + 1: planet2_index])
    else:
        return (planet_names[planet2_index + 1 : planet1_index])
