def f(a):
    """
    In a personalized learning management system, calculate the weighted impact score of completed core competency modules from a student's learning activity record. Given a list of module completion scores, compute the sum of squares for scores from core competency modules (represented by odd numbers) while excluding incomplete submissions (negative numbers), partial completions (non-integers), and skipped modules (zeros). If no valid core competency modules are found in the student's record, return 0 as the impact score. This weighted calculation helps determine the student's mastery level in essential course components while appropriately discounting supplementary modules.
    

    """
    return sum([i**2 for i in a if i > 0 and i%2!=0 and "." not in str(i)])
