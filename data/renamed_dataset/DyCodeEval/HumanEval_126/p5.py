def f(a):
    """
    As part of a learning analytics system, determine if a student's sequence of assessment scores demonstrates consistent academic progress. The scores should show a steady improvement pattern in ascending order to indicate successful learning progression. If a student receives the same score more than once, it signals a learning plateau requiring intervention, and the system should flag this as a non-progressive pattern. The assessment scores are always positive whole numbers, and the system needs to verify both the ascending pattern and the frequency of repeated scores to determine if additional learning support is needed. The analysis should return True only if scores are in ascending order and no score appears more than once, otherwise return False.
    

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
    
    
