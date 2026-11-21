def f(a, b):
    """
    In a classroom assessment system, you need to analyze student performance scores to identify standard-difficulty assignments. Given a sequence of assignment scores where some are marked as advanced-level (having 3 or more digits) and others as standard-level (having 1 or 2 digits), calculate the sum of all standard-level scores from the b most recent assignments. This analysis will help determine if recent assignments maintain an appropriate difficulty level for the class. For example, if looking at the 4 most recent assignments with scores [111, 21, 3, 4000], the sum of standard-level scores would be 24 (21 + 3). The sequence will contain between 1 and 100 scores, and b will never exceed the total number of assignments.
    

    """
    return sum(elem for elem in a[:b] if len(str(elem)) <= 2)
