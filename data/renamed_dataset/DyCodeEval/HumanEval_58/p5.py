def f(a: list, b: list):
    """
    Given two lists of suspicious banking transactions - one from online banking and another from ATM/mobile channels - find all unique transaction amounts that appear in both channels and return them in ascending order to identify cross-channel fraud patterns. The system must eliminate duplicate transaction amounts within each channel before comparison and ensure the final output contains only values that definitively appear in both channels.
    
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
