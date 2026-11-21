from typing import List


def f(a: List[float], b: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    >>> f([1.0, 2.0, 3.0], 0.5)
    False
    >>> f([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    for idx, elem in enumerate(a):
        for idx2, elem2 in enumerate(a):
            if idx != idx2:
                distance = abs(elem - elem2)
                if distance < b:
                    return True

    return False
