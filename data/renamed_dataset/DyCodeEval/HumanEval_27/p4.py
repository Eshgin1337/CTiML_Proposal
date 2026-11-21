def f(a: str) -> str:
    """
    To maintain consistent display formatting in the friend recommendation system, develop a function that inverts the case of each character in a user's display name, where uppercase letters become lowercase and vice versa. For example, a display name like "JohnDoe123" should be converted to "jOHNdOE123" to ensure uniform presentation when showing mutual friend suggestions across the platform.
    
    >>>f('Hello')
    'hELLO'
    """
    return a.swapcase()
