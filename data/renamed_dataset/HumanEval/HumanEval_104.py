def f(a):
    """Given a list of positive integers a. return a sorted list of all 
    elements that hasn't any even digit.

    Note: Returned list should be sorted in increasing order.
    
    For example:
    >>> f([15, 33, 1422, 1])
    [1, 15, 33]
    >>> f([152, 323, 1422, 10])
    []
    """
    odd_digit_elements = []
    for i in a:
        if all (int(c) % 2 == 1 for c in str(i)):
            odd_digit_elements.append(i)
    return sorted(odd_digit_elements)
