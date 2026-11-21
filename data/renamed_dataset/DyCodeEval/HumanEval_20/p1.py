from typing import List, Tuple

def f(a: List[float]) -> Tuple[float, float]:
    """
    Given a list of user similarity scores from your social network, find the two users with the most similar profiles by identifying the two closest numerical scores in the list. Return these two similarity scores in ascending order to help identify the best friendship recommendation match.
    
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
