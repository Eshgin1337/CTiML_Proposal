from typing import List


def f(a: List[str], b: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> f([], 'a')
    []
    >>> f(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [x for x in a if x.startswith(b)]
