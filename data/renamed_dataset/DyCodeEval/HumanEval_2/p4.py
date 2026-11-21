def f(a: float) -> float:
    """
    In a bank's fraud detection system, analyze transaction amounts to isolate their fractional dollar components for pattern recognition. Given a transaction amount in dollars, extract only the cents portion as a decimal value between 0 and 1 to identify potential micro-transaction fraud patterns. This cents extraction must work for any valid transaction amount, whether it's a small purchase or a large transfer.
    
    >>>f(3.5)
    0.5
    """
    return a % 1.0
