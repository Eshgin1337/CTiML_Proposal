def f(a: int) -> int:
    """
    Given the total number of posts in a content moderation queue, determine the largest possible sub-batch size (smaller than the total) that can evenly divide the total posts for parallel processing.
    
    >>>f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
