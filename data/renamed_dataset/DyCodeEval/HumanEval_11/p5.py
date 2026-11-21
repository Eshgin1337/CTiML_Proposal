from typing import List

def f(a: str, b: str) -> str:
    """
    Given two binary status strings representing traffic congestion and weather severity along a delivery route, where each position maps to a specific route segment, create a system to identify critical route segments requiring immediate re-routing. The first string indicates traffic status (1 for congestion, 0 for clear) while the second string represents weather conditions (1 for severe, 0 for normal) for each corresponding segment. Return a binary string where 1s indicate segments requiring immediate route adjustment (when either traffic or weather is problematic, but not both, as drivers are already avoiding segments with both issues).
    
    >>>f('010', '110')
    '100'
    """
    def xor(i, j):
        if i == j:
            return '0'
        else:
            return '1'

    return ''.join(xor(x, y) for x, y in zip(a, b))
