def f(a: int, b: int) -> int:
    """
    Calculate the largest number that evenly divides both the customer's successful credit card payments and total scheduled payments to help determine their payment consistency pattern for credit assessment.
    
    >>>f(3, 5)
    1
    >>>f(25, 15)
    5
    """
    while b:
        a, b = b, a % b
    return a
