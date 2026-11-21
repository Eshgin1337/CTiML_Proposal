def f(a: list):
    """
    Determine if user reports for a social media post are consistently rising or falling over time to identify potential content moderation patterns. Given a chronological sequence of user report counts for a post, return True if the reports are either steadily increasing or steadily decreasing, and False otherwise.
    
    >>>f([1, 2, 4, 20])
    True
    >>>f([1, 20, 4, 10])
    False
    >>>f([4, 1, 0, -10])
    True
    """
    if a == sorted(a) or a == sorted(a, reverse=True):
        return True
    return False
