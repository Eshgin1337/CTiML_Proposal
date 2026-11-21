from typing import List

def f(a: List[int]) -> List[int]:
    """
    In a hospital's patient database, you need to identify patients who have been admitted only once, filtering out those with multiple readmissions. Given a chronological list of patient encounter IDs, remove all IDs that appear more than once in the records, while maintaining the original order of the remaining IDs. The resulting list will represent only those patients who have had a single hospital visit, helping identify potentially lower-risk cases for the readmission analysis program.
    
    >>>f([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    c = collections.Counter(a)
    return [n for n in a if c[n] <= 1]
