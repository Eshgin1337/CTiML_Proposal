def f(a):
    """
    Given a customer's risk profile code containing mixed-case letters, calculate the total weight of their investment preferences by summing the ASCII values of uppercase letters only, where each uppercase letter represents a specific investment strategy indicator. The risk profile code follows a standardized format where uppercase letters serve as key markers for different investment approaches, while lowercase letters act as connectors.
    

    """
    if a == "": return 0
    return sum(ord(char) if char.isupper() else 0 for char in a)
