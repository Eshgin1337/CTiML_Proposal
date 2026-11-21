from typing import List

def f(a: int) -> List[int]:
    """
    Given a customer's total transaction count over a monitoring period, decompose this count into its fundamental frequency patterns by finding all prime factors. These prime factors should be arranged from the lowest to highest frequency, with each frequency listed as many times as it occurs in the complete pattern breakdown. The product of all identified frequency patterns must equal the original transaction count, ensuring no transaction patterns are missed or incorrectly counted in the fraud analysis.
    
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
