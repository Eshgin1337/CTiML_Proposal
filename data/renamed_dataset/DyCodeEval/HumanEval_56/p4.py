def f(a: str):
    """
    In a semester-long paired learning program, student engagement is tracked where starting an activity is marked as "<" and completing it is marked as ">". Given a student's activity record as a string of these markers, determine if the student has completed all activities they started. Return True if every started activity has been completed, indicating consistent engagement, and False if there are any incomplete activities that may signal dropout risk.
    
    >>>f("<")
    False
    >>>f("<>")
    True
    >>>f("<<><>>")
    True
    >>>f("><<>")
    False
    """
    depth = 0
    for b in a:
        if b == "<":
            depth += 1
        else:
            depth -= 1
        if depth < 0:
            return False
    return depth == 0
