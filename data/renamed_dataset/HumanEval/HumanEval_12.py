from typing import List, Optional


def f(a: List[str]) -> Optional[str]:
    """ Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> f([])

    >>> f(['a', 'b', 'c'])
    'a'
    >>> f(['a', 'bb', 'ccc'])
    'ccc'
    """
    if not a:
        return None

    maxlen = max(len(x) for x in a)
    for s in a:
        if len(s) == maxlen:
            return s
