def f(a: float) -> float:
    """
    In a busy emergency room, medical staff need to analyze the decimal portions of patient vital signs for precise triage assessment. Given a patient's vital measurement (such as temperature or oxygen saturation), create a function that isolates the decimal portion of the reading to help identify subtle but clinically significant variations. The function should take a positive vital sign measurement as input and return only the decimal portion of that measurement, which will be used in the hospital's triage prioritization algorithm.
    
    >>>f(3.5)
    0.5
    """
    return a % 1.0
