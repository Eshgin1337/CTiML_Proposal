from typing import List


def f(a: List[float]) -> float:
    """ For a given list of input numbers, calculate Mean Absolute Deviation
    around the mean of this dataset.
    Mean Absolute Deviation is the average absolute difference between each
    element and a centerpoint (mean in this case):
    MAD = average | x - x_mean |
    >>> f([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    mean = sum(a) / len(a)
    return sum(abs(x - mean) for x in a) / len(a)
