from typing import List, Tuple

def f(a: List[int]) -> List[int]:
    """
    Given a sequence of hourly parking occupancy counts from a monitored zone, determine the maximum number of occupied spaces observed up to each hour of the day. The resulting sequence will help parking management track peak usage patterns and make real-time decisions about space allocation and overflow routing.
    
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
