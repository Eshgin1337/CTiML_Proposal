def f(a, b, c):
    """
    In an adaptive learning system, educators need to verify if a student's performance aligns with their personalized learning targets. Create a function that evaluates whether a student's actual assessment score, their predicted performance score, and their target achievement score form a valid progression relationship. The function should determine if any one of these three scores equals the sum of the other two scores, but only when all three values are whole numbers. This validation helps identify if the student is meeting, exceeding, or falling short of expectations in a way that fits with the school's integer-based grading system. The function should return true if one score equals the sum of the other two and all numbers are integers, and false in all other cases. This validation is crucial for adjusting learning paths and ensuring appropriate academic support is provided.
    

    """
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
