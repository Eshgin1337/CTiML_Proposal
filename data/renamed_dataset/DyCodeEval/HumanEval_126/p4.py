def f(a):
    """
    As a transit maintenance supervisor, you need to verify if the maintenance priority scores for your fleet vehicles are properly organized for sequential servicing. Given a list of priority scores assigned to different vehicles, determine if these scores are in ascending order (representing increasing maintenance urgency) and ensure no more than two vehicles share the same priority level to avoid scheduling conflicts. The priority scores are positive integers, where higher numbers indicate more urgent maintenance needs. Your task is to confirm whether the maintenance schedule is valid by checking if the scores are properly sorted and don't have excessive duplicates.
    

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
    
    
