from typing import List, Tuple

def f(a: List[int]) -> List[int]:
    """
    Given hourly patient visit counts in an emergency room, determine for each hour the highest number of patients that have visited in a single hour from the start of tracking up to that current hour. This running maximum will help hospital administrators understand peak demand patterns and optimize staff scheduling.
    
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
