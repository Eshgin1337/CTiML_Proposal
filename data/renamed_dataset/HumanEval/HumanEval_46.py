def f(a: int):
    """The Fib4 number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    f(0) -> 0
    f(1) -> 0
    f(2) -> 2
    f(3) -> 0
    f(a) -> f(a-1) + f(a-2) + f(a-3) + f(a-4).
    Please write a function to efficiently compute the a-th element of the f number sequence.  Do not use recursion.
    >>> f(5)
    4
    >>> f(6)
    8
    >>> f(7)
    14
    """
    results = [0, 0, 2, 0]
    if a < 4:
        return results[a]

    for _ in range(4, a + 1):
        results.append(results[-1] + results[-2] + results[-3] + results[-4])
        results.pop(0)

    return results[-1]
