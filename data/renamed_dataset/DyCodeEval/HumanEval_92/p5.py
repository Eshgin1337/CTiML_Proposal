def f(a, b, c):
    """
    Design a social connection validator for a friend recommendation system that determines if users have a meaningful potential connection. The system takes three integer metrics: mutual friend count, shared interest count, and mutual interaction count. The recommendation should be approved (return true) if any one of these metrics equals the sum of the other two metrics, indicating a balanced social connection potential. For example, if two users have 5 mutual friends, 2 shared interests, and 7 mutual interactions, the recommendation would be approved since 7 equals the sum of 5 and 2. The system should only process whole number metrics and reject (return false) any cases with fractional values or where no metric equals the sum of the others. This validation helps ensure recommended connections are based on meaningful social patterns rather than random chance.
    

    """
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
