from typing import List

def f(a: List[float], b: float) -> bool:
    """
    Determine if any two transaction amounts in a customer's recent transaction history are more similar than a predefined suspicious threshold, which could indicate potential transaction splitting or fraudulent behavior. The threshold represents the minimum difference between transaction amounts that is considered normal, and any transactions with smaller differences should trigger an alert.
    
    >>>f([1.0, 2.0, 3.0], 0.5)
    False
    >>>f([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    for idx, elem in enumerate(a):
        for idx2, elem2 in enumerate(a):
            if idx != idx2:
                distance = abs(elem - elem2)
                if distance < b:
                    return True

    return False
