from typing import List

def f(a: List[float]) -> List[float]:
    """
    Transform a list of content risk scores into a normalized scale where the least risky post becomes 0 and the most risky post becomes 1, maintaining the relative risk relationships between all posts.
    
    >>>f([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    min_number = min(a)
    max_number = max(a)
    return [(x - min_number) / (max_number - min_number) for x in a]
