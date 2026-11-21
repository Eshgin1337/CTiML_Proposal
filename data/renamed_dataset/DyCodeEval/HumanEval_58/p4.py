def f(a: list, b: list):
    """
    Given a list of verified transaction amounts from a customer's credit card history and a list of recently flagged transactions under review, identify all unique transaction amounts that appear in both lists, sorted in ascending order, to help detect potential fraudulent patterns. This matching process helps analysts quickly identify which flagged transactions align with the customer's established spending patterns.
    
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
