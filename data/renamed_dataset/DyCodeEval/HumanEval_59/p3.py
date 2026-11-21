def f(a: int):
    """
    In a bank's transaction monitoring system, each suspicious transaction is assigned a composite identification number. Given a transaction ID number, determine the highest prime factor used in generating this composite identifier. This prime factor is crucial for the bank's cryptographic verification process and helps establish secure communication channels for investigating potentially fraudulent activities.
    
    >>>f(13195)
    29
    >>>f(2048)
    2
    """
    def is_prime(k):
        if k < 2:
            return False
        for i in range(2, k - 1):
            if k % i == 0:
                return False
        return True
    largest = 1
    for j in range(2, a + 1):
        if a % j == 0 and is_prime(j):
            largest = max(largest, j)
    return largest
