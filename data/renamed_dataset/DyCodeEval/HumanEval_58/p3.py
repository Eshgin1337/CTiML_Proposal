def f(a: list, b: list):
    """
    Given a list of historical legitimate transaction amounts and a list of recent transaction amounts, identify and sort all matching transaction values that appear in both lists to help detect potential transaction pattern similarities between confirmed legitimate activities and current behavior. The resulting sorted list of common transaction amounts will be used as one of the indicators in the fraud detection analysis.
    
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
