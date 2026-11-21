def f(a, b):
    """
    Given a non-empty array of integers a and an integer b, return
    the sum of the elements with at most two digits from the first b elements of a.

    Example:

        Input: a = [111,21,3,4000,5,6,7,8,9], b = 4
        Output: 24 # sum of 21 + 3

    Constraints:
        1. 1 <= len(a) <= 100
        2. 1 <= b <= len(a)
    """
    return sum(elem for elem in a[:b] if len(str(elem)) <= 2)
