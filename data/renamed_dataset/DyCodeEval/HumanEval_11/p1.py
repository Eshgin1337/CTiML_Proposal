from typing import List

def f(a: str, b: str) -> str:
    """
    Given two binary signal patterns from redundant medical sensors monitoring a patient's vital signs, develop a system to detect discrepancies between the readings. The system should compare the signals using a binary XOR operation, where matching readings produce a 0 and mismatched readings produce a 1 in the result. The final output should be a binary string highlighting potential measurement errors, where each 1 in the result indicates a point of disagreement between the sensors that requires medical staff attention.
    
    >>>f('010', '110')
    '100'
    """
    def xor(i, j):
        if i == j:
            return '0'
        else:
            return '1'

    return ''.join(xor(x, y) for x, y in zip(a, b))
