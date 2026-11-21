def f(a, b):
    """You are given two positive integers a and b, and your task is to compute the
    average of the integers from a through b (including a and b). 
    Round the answer to the nearest integer and convert that to binary.
    If a is greater than b, return -1.
    Example:
    f(1, 5) => "0b11"
    f(7, 5) => -1
    f(10, 20) => "0b1111"
    f(20, 33) => "0b11010"
    """
    if b < a:
        return -1
    summation = 0
    for i in range(a, b+1):
        summation += i
    return bin(round(summation/(b - a + 1)))
