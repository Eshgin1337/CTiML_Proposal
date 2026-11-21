from typing import List, Tuple

def f(a: List[float]) -> Tuple[float, float]:
    """
    Given a list of current market interest rates for similar loan products, find and return the two most similar rates to identify the optimal competitive range for personalized customer loan offers, with the lower rate listed first. The rates list will always contain at least two values and the returned rates should be the pair with the smallest difference between them.
    
    >>>f([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>>f([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    closest_pair = None
    distance = None

    for idx, elem in enumerate(a):
        for idx2, elem2 in enumerate(a):
            if idx != idx2:
                if distance is None:
                    distance = abs(elem - elem2)
                    closest_pair = tuple(sorted([elem, elem2]))
                else:
                    new_distance = abs(elem - elem2)
                    if new_distance < distance:
                        distance = new_distance
                        closest_pair = tuple(sorted([elem, elem2]))

    return closest_pair
