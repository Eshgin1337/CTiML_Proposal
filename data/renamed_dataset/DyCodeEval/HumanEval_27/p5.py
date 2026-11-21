def f(a: str) -> str:
    """
    In a hospital's patient management system, you need to invert the case format of patient record identifiers to maintain database consistency across different departments. Write a function that takes a patient record identifier string and converts all lowercase letters to uppercase and all uppercase letters to lowercase, while preserving any non-alphabetic characters in their original form.
    
    >>>f('Hello')
    'hELLO'
    """
    return a.swapcase()
