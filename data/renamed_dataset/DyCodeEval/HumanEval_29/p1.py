from typing import List

def f(a: List[str], b: str) -> List[str]:
    """
    Given a catalog of educational modules identified by their course codes, find all courses that belong to a specific academic track by filtering for those whose codes start with the designated track prefix. For example, filtering modules with prefix "MATH" would return all mathematics courses from the catalog, while filtering with "CS" would return all computer science courses.
    
    >>>f([], 'a')
    []
    >>>f(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [x for x in a if x.startswith(b)]
