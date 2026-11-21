def f(a):
    """
    In a hospital's patient monitoring system, you need to analyze a patient's historical medical data to identify significant recurring risk factors. You are given a list of positive integers where each number represents the severity level of different clinical indicators (such as 1 for mild, 2 for moderate, etc.). Your task is to find the highest severity level that appears in the patient's history at least as many times as its own value, indicating a persistent medical concern. For example, if severity level 3 appears at least 3 times in the records, it would be considered significant. If multiple such severity levels exist, return the highest one, and if no severity level meets this criterion, return -1. This analysis helps identify the most critical recurring medical patterns that warrant immediate attention.
    

    """
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
