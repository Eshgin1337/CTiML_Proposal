def f(a):
    """
    In a bank's fraud detection system, determine how many possible transaction IDs of length a could be flagged for review based on the rule that the ID must either begin or end with 1. Each transaction ID must be exactly a digits long and contain only positive integers, with no leading zeros allowed.
    

    """
    if a == 1: return 1
    return 18 * (10 ** (a - 2))
