from typing import List, Tuple

def f(a: List[int]) -> List[int]:
    """
    Design a fraud monitoring system that tracks the highest transaction amount observed at each point in a sequence of credit card purchases. For each new transaction in the chronological sequence, the system should maintain and output the maximum transaction value encountered up to that moment, helping identify potential spending pattern anomalies in real-time.
    
    >>>f([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    running_max = None
    result = []

    for n in a:
        if running_max is None:
            running_max = n
        else:
            running_max = max(running_max, n)

        result.append(running_max)

    return result
