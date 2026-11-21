from typing import List

def f(a: List[int]) -> List[int]:
    """
    In a patient's medication record containing prescription identification codes from multiple healthcare providers, identify all medications that have been prescribed only once to prevent dangerous duplicate prescriptions. Remove any medication codes that appear multiple times in the record, as these represent potential prescription duplicates from different providers. Return the remaining medication codes in their original prescription order to create a verified safe medication list.
    
    >>>f([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    c = collections.Counter(a)
    return [n for n in a if c[n] <= 1]
