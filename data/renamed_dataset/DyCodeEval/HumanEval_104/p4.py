def f(a):
    """
    A transit authority needs to identify viable bus routes during peak traffic conditions. Given a list of bus route numbers, find all routes that contain only odd digits in their identification numbers, as these represent paths that are currently optimal for operation based on traffic patterns. Return these route numbers in ascending order to help dispatchers efficiently allocate buses to the most suitable paths. For example, if route numbers include 123, 246, 135, and 357, only routes 135 and 357 would be selected as they contain exclusively odd digits.
    
    >>>f([15, 33, 1422, 1])
    [1, 15, 33]
    >>>f([152, 323, 1422, 10])
    []
    """
    odd_digit_elements = []
    for i in a:
        if all (int(c) % 2 == 1 for c in str(i)):
            odd_digit_elements.append(i)
    return sorted(odd_digit_elements)
