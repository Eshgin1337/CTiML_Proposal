def f(a: int, b: int) -> int:
    """
    Find the largest number of learning modules that can be evenly grouped into both the student's completed modules and the total curriculum modules to create balanced learning segments.
    
    >>>f(3, 5)
    1
    >>>f(25, 15)
    5
    """
    while b:
        a, b = b, a % b
    return a
