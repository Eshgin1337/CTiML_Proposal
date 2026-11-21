def f(a: list):
    """
    Given hourly passenger counts from bus stops along a route, create a modified schedule where the passenger counts at regular stops remain unchanged, but the counts at major transit hubs are rearranged in ascending order. The resulting schedule should maintain the original sequence of regular stops (odd-indexed positions) while sorting only the passenger counts at transit hubs (even-indexed positions) to help planners identify capacity patterns.
    
    >>>f([1, 2, 3])
    [1, 2, 3]
    >>>f([5, 6, 3, 4])
    [3, 6, 5, 4]
    """
    evens = a[::2]
    odds = a[1::2]
    evens.sort()
    ans = []
    for e, o in zip(evens, odds):
        ans.extend([e, o])
    if len(evens) > len(odds):
        ans.append(evens[-1])
    return ans
