def f(a):
    """
    As a financial advisor, you need to analyze customer transaction patterns to identify the most significant recurring financial behaviors for targeted recommendations. Given a list of transaction frequencies where each positive integer represents how many times a specific financial activity occurs in a customer's banking pattern, find the largest financial activity type that occurs at least as many times as its activity identifier number. For example, if activity type 3 appears exactly 3 times in the pattern, it would be a candidate. If multiple activities meet this criterion, return the largest one. If no activity meets this requirement, return -1 to indicate no significant recurring patterns were found. This analysis will help determine which financial behaviors are consistently repeated enough to form the basis for personalized financial planning recommendations.
    

    """
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
