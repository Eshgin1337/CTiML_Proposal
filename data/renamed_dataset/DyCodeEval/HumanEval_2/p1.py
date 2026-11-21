def f(a: float) -> float:
    """
    At a busy urban intersection, traffic sensors measure the flow rate in vehicles per minute, providing readings that include both complete vehicle counts and partial vehicle detection during measurement intervals. For precise traffic optimization, you need to extract only the partial vehicle count portion from the sensor reading. Write a function that takes the measured flow rate and returns only the decimal portion representing the partial vehicle count.
    
    >>>f(3.5)
    0.5
    """
    return a % 1.0
