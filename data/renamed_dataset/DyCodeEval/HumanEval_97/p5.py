def f(a, b):
    """
    In an automated essay grading system, you need to implement a final score calculation function that processes two assessment scores. The function should multiply only the rightmost digits of both input scores to generate a weighted contribution to the student's final grade. Each input score can be any valid integer (positive or negative), representing different assessment criteria such as content quality, grammar, and structure. For example, if the content quality score is 148 and the grammar score is 412, the function should return 16 as their unit digits' product. The system must handle all valid integer scores, including cases where one or both scores are negative, and situations where either score ends in zero. This calculation method ensures that only the most granular level of each assessment criterion influences the final weighted score.
    

    """
    return abs(a % 10) * abs(b % 10)
