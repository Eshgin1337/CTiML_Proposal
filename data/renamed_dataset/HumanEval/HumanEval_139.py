def f(a):
    """The Brazilian factorial is defined as:
    brazilian_factorial(a) = a! * (a-1)! * (a-2)! * ... * 1!
    where a > 0

    For example:
    >>> f(4)
    288

    The function will receive an integer as input and should return the special
    factorial of this integer.
    """
    fact_i = 1
    special_fact = 1
    for i in range(1, a+1):
        fact_i *= i
        special_fact *= fact_i
    return special_fact
