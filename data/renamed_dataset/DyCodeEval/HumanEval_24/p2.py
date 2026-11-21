def f(a: int) -> int:
    """
    Given a suspicious bank transaction amount, find the largest possible recurring payment value that could have been used to build up the total amount through multiple identical transactions.
    
    >>>f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
