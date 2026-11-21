def f(a):
    """
    In a content moderation system, you are tasked with calculating the total severity impact score for a batch of flagged social media posts. Each post has been assigned a preliminary risk score, which can be decimal or negative, based on automated content analysis. To ensure proper weighting of severe violations, you must first round up each risk score to the nearest integer, then square these values, and finally sum them to produce the batch's total severity impact score. This final score helps determine the urgency of moderation review and potential action needed. The system needs to handle both confirmed violations (positive scores) and disputed cases (negative scores) while maintaining the amplification effect of squaring for more severe content violations. For example, if three posts are flagged with risk scores of [1.4, 4.2, 0], the total severity impact score would be 29, reflecting the cumulative weighted impact of these posts.
    

    """
    import math
    squared = 0
    for i in a:
        squared += math.ceil(i)**2
    return squared
