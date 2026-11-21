from typing import List

def f(a: List[float]) -> List[float]:
    """
    Given a set of raw content violation scores from multiple detection algorithms, normalize them to a 0-1 scale where the least severe violation becomes 0 and the most severe violation becomes 1, maintaining the relative severity relationships between all scores.
    
    >>>f([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    min_number = min(a)
    max_number = max(a)
    return [(x - min_number) / (max_number - min_number) for x in a]
