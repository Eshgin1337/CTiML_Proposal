def f(a):
    """
    In a content moderation system where post IDs are a-digit positive integers, determine how many posts will be flagged for priority review, given that posts with IDs starting or ending with 1 require immediate attention. For example, in a 3-digit system, posts with IDs like 123, 101, and 151 would be flagged, while 234 and 567 would not.
    

    """
    if a == 1: return 1
    return 18 * (10 ** (a - 2))
