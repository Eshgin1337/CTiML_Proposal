def f(a: int) -> int:
    """
    Given a post's total interaction count, determine the highest engagement milestone threshold (lower than the total count) that the post has fully achieved, where milestones must be factors of the total interaction count.
    
    >>>f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
