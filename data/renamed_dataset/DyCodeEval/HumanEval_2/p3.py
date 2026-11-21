def f(a: float) -> float:
    """
    In a personalized learning analytics system, you need to isolate the fractional improvement in a student's assessment score to track micro-progress. Given a student's test score as a decimal number, create a function that extracts only the decimal portion of the score (the part after the decimal point). The decimal portion represents the incremental progress beyond the last full point achieved, which is essential for fine-tuned learning path adjustments.
    
    >>>f(3.5)
    0.5
    """
    return a % 1.0
