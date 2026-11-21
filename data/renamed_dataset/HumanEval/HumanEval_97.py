def f(a, b):
    """Complete the function that takes two integers and returns 
    the product of their unit digits.
    Assume the input is always valid.
    Examples:
    f(148, 412) should return 16.
    f(19, 28) should return 72.
    f(2020, 1851) should return 0.
    f(14,-15) should return 20.
    """
    return abs(a % 10) * abs(b % 10)
