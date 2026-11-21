def f(a):
    """
    In a personalized learning system that assigns a-digit student identification codes, determine how many possible ID combinations are available for special learning tracks, where these tracks must use IDs that either start or end with 1. The identification codes must be positive integers and contain exactly a digits, with no leading zeros allowed.
    

    """
    if a == 1: return 1
    return 18 * (10 ** (a - 2))
