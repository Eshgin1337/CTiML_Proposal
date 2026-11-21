def f(a, b):
    """
    Given an array a of integers and a positive integer b, return a sorted list 
    of length b with the maximum b numbers in a.

    Example 1:

        Input: a = [-3, -4, 5], b = 3
        Output: [-4, -3, 5]

    Example 2:

        Input: a = [4, -4, 4], b = 2
        Output: [4, 4]

    Example 3:

        Input: a = [-3, 2, 1, 2, -1, -2, 1], b = 1
        Output: [2]

    Note:
        1. The length of the array will be in the range of [1, 1000].
        2. The elements in the array will be in the range of [-1000, 1000].
        3. 0 <= b <= len(a)
    """
    if b == 0:
        return []
    a.sort()
    ans = a[-b:]
    return ans
