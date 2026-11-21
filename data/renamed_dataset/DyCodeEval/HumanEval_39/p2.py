def f(a: int):
    """
    In a bank's fraud detection system, implement a function that returns the a-th transaction checkpoint number from a specialized sequence where each number must follow both the Fibonacci growth pattern (mimicking natural transaction progression) and be prime (ensuring unique verification properties). The checkpoint numbers are critical for validating transaction authenticity and must maintain both mathematical properties to be considered valid in the sequence.
    
    >>>f(1)
    2
    >>>f(2)
    3
    >>>f(3)
    5
    >>>f(4)
    13
    >>>f(5)
    89
    """
    import math

    def is_prime(p):
        if p < 2:
            return False
        for k in range(2, min(int(math.sqrt(p)) + 1, p - 1)):
            if p % k == 0:
                return False
        return True
    f = [0, 1]
    while True:
        f.append(f[-1] + f[-2])
        if is_prime(f[-1]):
            a -= 1
        if a == 0:
            return f[-1]
