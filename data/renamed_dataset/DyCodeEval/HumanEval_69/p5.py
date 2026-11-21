def f(a):
    """
    As a content moderation system analyst, you need to identify critical patterns in AI-flagged harmful content on your social media platform. You are given a list of category IDs, where each ID represents a specific type of harmful content detected by the AI system. Your task is to find the highest category ID number where the number of times that category was flagged (its frequency in the list) is at least equal to or greater than the ID number itself. This would indicate a significant pattern of repeated harmful content that requires immediate moderator attention. If no category meets this criterion (meaning no harmful content type appears frequently enough to warrant immediate attention), return -1 to indicate no urgent patterns were detected. This analysis helps prioritize moderation efforts by identifying the most frequently occurring harmful content categories that meet the threshold for immediate review.
    

    """
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
