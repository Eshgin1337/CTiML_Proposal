def f(a: list):
    """
    Determine if a customer's credit score history shows a consistent upward or downward trend over time to assess their loan eligibility. The credit monitoring system should return True if the sequence of credit scores is either consistently improving or consistently declining, and False if the trend fluctuates or remains flat. A consistently improving credit score history may qualify for better loan terms, while a consistently declining pattern may require additional review.
    
    >>>f([1, 2, 4, 20])
    True
    >>>f([1, 20, 4, 10])
    False
    >>>f([4, 1, 0, -10])
    True
    """
    if a == sorted(a) or a == sorted(a, reverse=True):
        return True
    return False
