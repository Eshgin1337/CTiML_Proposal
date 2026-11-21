def f(a: str) -> str:
    """
    In a medication tracking system, convert patient status messages between patient-facing and clinical alert formats by flipping the case of each character in the message string, where uppercase letters become lowercase and vice versa. The converted message must maintain all non-alphabetic characters in their original form while only transforming alphabetic characters.
    
    >>>f('Hello')
    'hELLO'
    """
    return a.swapcase()
