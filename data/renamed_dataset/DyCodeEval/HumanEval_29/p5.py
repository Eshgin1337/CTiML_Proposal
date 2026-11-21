from typing import List

def f(a: List[str], b: str) -> List[str]:
    """
    In a social networking platform's friend recommendation system, filter through a user's list of interests to find all hobbies and activities that begin with a specific interest category keyword to identify potential friend matches. The system should return only those interests that start with the given category keyword to help create more targeted friend suggestions based on shared interests.
    
    >>>f([], 'a')
    []
    >>>f(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [x for x in a if x.startswith(b)]
