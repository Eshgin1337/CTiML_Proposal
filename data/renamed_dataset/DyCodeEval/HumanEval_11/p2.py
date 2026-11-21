from typing import List

def f(a: str, b: str) -> str:
    """
    In an automated assessment system, you need to compare a student's submitted answers with the correct answer key to identify discrepancies. Given a student's answer pattern and the correct answer pattern (both represented as binary strings where 1s indicate selected/correct answers and 0s indicate unselected/incorrect answers), develop a function that performs a binary XOR operation to identify mismatched answers. Return the resulting comparison string where 1s indicate incorrect student responses and 0s indicate correct responses.
    
    >>>f('010', '110')
    '100'
    """
    def xor(i, j):
        if i == j:
            return '0'
        else:
            return '1'

    return ''.join(xor(x, y) for x, y in zip(a, b))
