def f(a, b, c):
    """
    As part of a student performance analysis system, develop a function that evaluates whether a student's achievement in one subject area equals the combined achievements in their other two subjects. The function should accept three academic scores as input, with each score representing performance in different subject areas. The evaluation should only consider whole number scores, as the school's grading policy requires rounding to integer values. The function should return true if any one subject score equals the sum of the other two scores, and all scores are whole numbers. The function should return false if the scores include partial points or if no single score equals the sum of the other two scores. This analysis helps identify whether a student is excelling significantly in one area relative to their combined performance in other subjects.
    

    """
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
