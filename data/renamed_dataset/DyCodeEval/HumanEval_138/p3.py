def f(a):
    """
    Determine if a given number of flagged social media posts can be distributed among exactly 4 moderation teams, where each team must receive an even number of posts to maintain workload balance.
    

    """
    return a%2 == 0 and a >= 8
