from typing import List

def f(a: int) -> List[int]:
    """
    In a bank's fraud detection system, analyze a given number of suspicious transactions a by breaking it down into its fundamental fraud pattern frequencies. Identify all prime transaction intervals that, when multiplied together, equal the total number of observed transactions a. List these prime intervals in ascending order, with each interval appearing as many times as it occurs in the pattern decomposition.
    
    >>>f(8)
    [2, 2, 2]
    >>>f(25)
    [5, 5]
    >>>f(70)
    [2, 5, 7]
    """
    import math
    fact = []
    i = 2
    while i <= int(math.sqrt(a) + 1):
        if a % i == 0:
            fact.append(i)
            a //= i
        else:
            i += 1

    if a > 1:
        fact.append(a)
    return fact
