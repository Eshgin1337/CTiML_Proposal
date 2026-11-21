def f(a, b, c):
    """
    Design a fraud detection function for a banking system that analyzes three monetary values to identify potentially suspicious transaction patterns. The function should verify if any single transaction amount equals the sum of two related financial movements, which could indicate legitimate split payments or suspicious structuring behavior. The system should only process whole dollar amounts, rejecting any transactions involving cents or partial amounts. The function must return true if one monetary value matches the sum of the other two values and all amounts are whole numbers, indicating a pattern that requires further review. It should return false if the amounts contain decimals or if no such summation pattern is found. This validation is part of the bank's first-line defense against transaction structuring, where fraudsters might attempt to disguise large transactions as smaller split payments.
    

    """
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
