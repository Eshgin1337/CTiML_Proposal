def f(a):
    """
    Create a function that calculates a student's achievement score by summing the ASCII values of milestone markers (represented by uppercase letters) in their learning activity log, while ignoring regular activities (lowercase letters). The function should take a student's activity log string as input and output their total achievement score, where each uppercase letter represents a specific educational milestone they've reached.
    

    """
    if a == "": return 0
    return sum(ord(char) if char.isupper() else 0 for char in a)
