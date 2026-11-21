def f(a):
    """Evaluate whether the given number a can be written as the sum of exactly 4 positive even numbers
    Example
    f(4) == False
    f(6) == False
    f(8) == True
    """
    return a%2 == 0 and a >= 8
