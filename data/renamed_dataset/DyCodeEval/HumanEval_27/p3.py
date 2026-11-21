def f(a: str) -> str:
    """
    In a learning management system, transform the case formatting of student activity status indicators to ensure consistent visual hierarchy, where completed activities should appear in lowercase and in-progress/not-started activities in uppercase. Given a status indicator string, write a function that inverts the case of each character while preserving the original character sequence.
    
    >>>f('Hello')
    'hELLO'
    """
    return a.swapcase()
