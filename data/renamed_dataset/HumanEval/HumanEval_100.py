def f(a):
    """
    Given a positive integer a, you have to make a pile of a levels of stones.
    The first level has a stones.
    The number of stones in the next level is:
        - the next odd number if a is odd.
        - the next even number if a is even.
    Return the number of stones in each level in a list, where element at index
    i represents the number of stones in the level (i+1).

    Examples:
    >>> f(3)
    [3, 5, 7]
    """
    return [a + 2*i for i in range(a)]
