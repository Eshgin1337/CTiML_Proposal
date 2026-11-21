from typing import List

def f(a: List[float]) -> List[float]:
    """
    Transform a set of student performance scores into a normalized scale where the lowest score becomes 0 and the highest score becomes 1, enabling fair comparison across different learning modules and automatic difficulty adjustments.
    
    >>>f([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    min_number = min(a)
    max_number = max(a)
    return [(x - min_number) / (max_number - min_number) for x in a]
