from typing import List

def f(a: List[str], b: str) -> List[str]:
    """
    Given a list of usernames from your social network's mutual connections, find all users whose usernames begin with a specific pattern to help identify potential friends who might be part of the same organization or community. The pattern matching should be case-sensitive and only consider the starting characters of each username.
    
    >>>f([], 'a')
    []
    >>>f(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [x for x in a if x.startswith(b)]
