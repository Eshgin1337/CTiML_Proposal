def f(a: list, b: list):
    """
    Given a list of current suspicious transaction amounts detected by the primary monitoring system and a list of historically confirmed fraudulent transaction amounts, find all unique transaction values that appear in both lists and return them in ascending order to identify potential ongoing fraud patterns matching historical cases.
    
    >>>f([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>>f([5, 3, 2, 8], [3, 2])
    [2, 3]
    """
    ret = set()
    for e1 in a:
        for e2 in b:
            if e1 == e2:
                ret.add(e1)
    return sorted(list(ret))
