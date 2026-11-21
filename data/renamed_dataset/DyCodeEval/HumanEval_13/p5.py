def f(a: int, b: int) -> int:
    """
    Determine the optimal frequency for patient follow-up appointments by finding the largest number of days that evenly divides both the time since the patient's last admission and their historical readmission interval.
    
    >>>f(3, 5)
    1
    >>>f(25, 15)
    5
    """
    while b:
        a, b = b, a % b
    return a
