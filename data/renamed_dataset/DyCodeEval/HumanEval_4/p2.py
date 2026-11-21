from typing import List

def f(a: List[float]) -> float:
    """
    Calculate how much a customer's credit card transactions typically deviate from their average spending pattern by finding the Mean Absolute Deviation of their transaction amounts. This metric helps identify potentially fraudulent activity by measuring how far each transaction typically strays from the customer's mean transaction value, with larger deviations potentially indicating suspicious purchases.
    
    >>>f([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    mean = sum(a) / len(a)
    return sum(abs(x - mean) for x in a) / len(a)
