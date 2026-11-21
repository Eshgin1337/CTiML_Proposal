def f(a):
    """
    As part of an academic performance monitoring system, determine if a student's sequence of quiz scores shows consistent improvement over time. The scores should demonstrate a strictly increasing pattern to confirm steady progress. While it's acceptable for a student to achieve the same score twice across the sequence, receiving the same score more than twice raises an academic integrity flag that requires review. Given a sequence of non-negative integer quiz scores, determine if the student's performance meets these improvement and integrity criteria. A valid performance sequence must be in ascending order and contain no more than two instances of any single score.
    

    """
    count_digit = dict([(i, 0) for i in a])
    for i in a:
        count_digit[i]+=1 
    if any(count_digit[i] > 2 for i in a):
        return False
    if all(a[i-1] <= a[i] for i in range(1, len(a))):
        return True
    else:
        return False
    
    
