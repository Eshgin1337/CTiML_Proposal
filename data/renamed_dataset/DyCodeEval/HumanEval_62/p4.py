def f(a: list):
    """
    In a real-time fraud detection system, transaction patterns are modeled using a polynomial function where each coefficient represents different temporal patterns of user transactions. The coefficients are stored in an array where the first element represents the baseline transaction rate, the second element represents the linear change rate, the third represents quadratic changes, and so on. Given these coefficients that model normal transaction behavior, you need to calculate the rate of change in transaction patterns to identify sudden behavioral shifts. The rate of change is mathematically represented as the derivative of the original polynomial, maintaining the same array structure where each element represents the coefficient of the corresponding term in the derivative. This derivative polynomial will help detect rapid changes in transaction frequency that could indicate potential fraudulent activity. Your task is to implement a function that takes an array of transaction pattern coefficients and returns a new array representing the derivative coefficients that will be used for real-time fraud monitoring.
    
    >>>f([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>>f([1, 2, 3])
    [2, 6]
    """
    return [(i * x) for i, x in enumerate(a)][1:]
