from typing import List

def f(a: str, b: str) -> str:
    """
    A patient's daily medication schedule is represented by a string of 1s and 0s, where 1 indicates a scheduled dose and 0 indicates no scheduled dose. The patient's actual medication intake is tracked in another string using the same format, where 1 means the dose was taken and 0 means it wasn't taken. Create a system that compares these two strings to identify discrepancies between scheduled and taken doses, where a mismatch (either a missed scheduled dose or an unscheduled dose taken) should be flagged in the resulting string as 1, and matches should be marked as 0.
    
    >>>f('010', '110')
    '100'
    """
    def xor(i, j):
        if i == j:
            return '0'
        else:
            return '1'

    return ''.join(xor(x, y) for x, y in zip(a, b))
