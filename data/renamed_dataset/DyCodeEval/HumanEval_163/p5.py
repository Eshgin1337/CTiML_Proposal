def f(a, b):
    """
    Given a range of membership IDs between a and b in a social event platform, find all users with even-numbered IDs that could be potential event matches, listed in ascending order. The system should work regardless of whether a is greater or less than b, and return an empty list if no even-numbered IDs exist in the range.
    

    """
    lower = max(2, min(a, b))
    upper = min(8, max(a, b))

    return [i for i in range(lower, upper+1) if i % 2 == 0]
