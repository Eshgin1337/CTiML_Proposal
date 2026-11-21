def f(a: int):
    """
    In a real-time fraud detection system, analysts need to calculate a risk score for each transaction based on a specialized pattern analysis called the TransactionRisk sequence. The TransactionRisk score for any given analysis depth a is calculated by combining the risk scores of the three preceding analysis cycles (a-1, a-2, and a-3), where the initial conditions are defined as TransactionRisk(0) = 0, TransactionRisk(1) = 0, and TransactionRisk(2) = 1. Implement a function that efficiently computes the TransactionRisk score for any given analysis depth a to determine the composite fraud risk level for the current transaction.
    
    >>>f(1)
    0
    >>>f(5)
    4
    >>>f(8)
    24
    """
    if a == 0:
        return 0
    if a == 1:
        return 0
    if a == 2:
        return 1
    return f(a - 1) + f(a - 2) + f(a - 3)
