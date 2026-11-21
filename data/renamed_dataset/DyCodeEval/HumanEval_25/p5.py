from typing import List

def f(a: int) -> List[int]:
    """
    Given the total number of potential event connections in a user's social network, break it down into its fundamental community sizes (represented by prime numbers) that can be multiplied together to form the original network size. List these community sizes in ascending order, with each size appearing as many times as it contributes to the total network structure. The product of all these community sizes must equal the original network size.
    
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
