def f(a: int):
    """
    In the bank's credit scoring algorithm, each applicant's risk score is calculated using a proprietary multiplier that needs to be analyzed for its component risk weights. Given a credit risk score multiplier, determine the largest prime risk weight that contributes to the final score calculation. The risk score multiplier is guaranteed to be a composite number greater than 1, and identifying its largest prime factor will reveal the most influential risk component in the scoring system.
    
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
