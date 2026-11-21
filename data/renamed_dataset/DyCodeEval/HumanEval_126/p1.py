def f(a):
    """
    As part of a writing assessment system, determine if a student's sequence of essay scores shows consistent improvement over the semester. Given a series of standardized writing scores, verify if they are in strictly ascending order, representing steady progress. The system should flag potential academic integrity concerns by returning False if any score appears more than once in the sequence, as identical scores across multiple submissions may indicate unauthorized collaboration. All scores are non-negative integers on the standardized assessment scale. A single score or a truly progressive sequence with no more than one instance of each score indicates valid improvement (True), while any sequence with multiple identical scores or scores out of ascending order indicates a concern (False).
    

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
    
    
