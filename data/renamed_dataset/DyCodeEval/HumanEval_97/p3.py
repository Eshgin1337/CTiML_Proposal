def f(a, b):
    """
    In a bank's fraud detection system, analysts need to compare transaction patterns by examining the final digits of transaction amounts. Given two transaction amounts, create a function that calculates the product of their unit digits to generate a pattern recognition score. This score helps identify potential fraudulent activities by comparing current transactions with historical patterns. The function should accept two transaction amounts (positive or negative) and return the product of their unit digits, regardless of decimal points or transaction signs. The system must handle any valid transaction amount and consistently return a single-digit or two-digit score based on the multiplication of the unit digits. For example, comparing transactions of $148.00 and $412.00 would yield a pattern score of 16, while transactions of $2020.00 and $1851.00 would yield a pattern score of 0.
    

    """
    return abs(a % 10) * abs(b % 10)
