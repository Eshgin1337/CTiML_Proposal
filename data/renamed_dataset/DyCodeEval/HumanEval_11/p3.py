from typing import List

def f(a: str, b: str) -> str:
    """
    Given a patient's current vital sign anomaly pattern and a reference pattern from historical deterioration cases, both represented as binary sequences, determine the discrepancies between them using binary XOR comparison. The current pattern and reference pattern are strings of equal length containing only 1s and 0s, where each position represents the presence or absence of specific physiological anomalies. Return a binary string showing where the current pattern differs from the reference pattern, with 1s indicating positions where the patterns don't match and 0s where they do.
    
    >>>f('010', '110')
    '100'
    """
    def xor(i, j):
        if i == j:
            return '0'
        else:
            return '1'

    return ''.join(xor(x, y) for x, y in zip(a, b))
