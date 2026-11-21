def f(a, b):
    """
    Design a function for a social event recommendation system that compares engagement scores between a user and their friend to determine who shows higher interest in specific event types. The function should accept engagement scores in various formats including whole numbers, decimal numbers, or text-based ratings (where decimals can be written with either periods or commas). The function must return the higher engagement score in its original format to identify the user who should receive priority for similar event recommendations. If both users show identical engagement levels, return None to indicate equal interest. The comparison should work seamlessly across different score formats while maintaining data type consistency in the output. The function should handle cases where one user's score might be "5,1" and another's could be either 6 or "6", ensuring accurate comparison regardless of the input format.
    

    """
    temp_a, temp_b = a, b
    if isinstance(temp_a, str): temp_a = temp_a.replace(',','.')
    if isinstance(temp_b, str): temp_b = temp_b.replace(',','.')
    if float(temp_a) == float(temp_b): return None
    return a if float(temp_a) > float(temp_b) else b 
