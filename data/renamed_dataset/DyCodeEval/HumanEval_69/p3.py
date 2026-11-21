def f(a):
    """
    In a social media platform's content recommendation system, you need to analyze user interaction patterns across different content categories. Given a list of content category IDs, where each ID appears multiple times based on user interactions (likes, shares, comments), find the highest category ID where the number of user interactions with that category is at least equal to the category ID itself. For example, if category ID 3 appears 4 times in the interaction list, it's a valid candidate because its frequency (4) exceeds its ID value (3). If no content category meets this criterion, return -1 to indicate no suitable recommendations. This analysis helps identify popular content categories that have achieved meaningful engagement levels proportional to their category classification.
    

    """
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
