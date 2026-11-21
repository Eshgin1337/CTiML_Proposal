from typing import List

def f(a: int) -> List[int]:
    """
    Design a fraud pattern analyzer that decomposes a suspicious transaction amount into its fundamental fraud indicators. Given a transaction value, break it down into its prime components, where each component represents a basic fraud pattern, and the frequency of each component indicates how often that pattern occurs in the suspicious activity. The components must be arranged from smallest to largest, and their product must equal the original transaction amount to maintain the integrity of the analysis.
    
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
