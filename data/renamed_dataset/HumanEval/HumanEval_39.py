def f(a: int):
    """
    f returns a-th number that is a Fibonacci number and it's also prime.
    >>> f(1)
    2
    >>> f(2)
    3
    >>> f(3)
    5
    >>> f(4)
    13
    >>> f(5)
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
