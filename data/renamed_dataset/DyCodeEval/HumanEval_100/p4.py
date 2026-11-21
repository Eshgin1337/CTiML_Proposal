def f(a):
    """
    A patient is currently taking a different medications, and the healthcare system needs to analyze potential drug interactions by grouping them into different timing intervals. Starting with the first interval containing a medications, subsequent intervals are determined by a systematic pattern: if the current number of medications is odd, the next interval will contain the next odd number of potential interactions, while if it's even, the next interval will contain the next even number of interactions. This pattern continues for a intervals, helping pharmacists identify and monitor potential drug interaction clusters throughout the day. The system needs to calculate and return the number of potential drug interactions that need to be monitored for each time interval, where each value represents the interaction count for that specific interval. This analysis helps healthcare providers systematically evaluate medication timing and potential interaction risks across all prescribed medications.
    
    >>>f(3)
    [3, 5, 7]
    """
    return [a + 2*i for i in range(a)]
