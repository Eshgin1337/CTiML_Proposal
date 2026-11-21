def f(a):
    """
    As an education data analyst, you need to identify significant patterns in student assignment completion rates to develop targeted interventions. Given a list of completed assignments per subject for a student, find the highest number of assignments that appears in the student's record at least as many times as the number itself. For example, if completing 3 assignments occurs at least 3 times across different subjects, this pattern would be relevant. If a student completes 4 assignments in exactly 3 subjects, this pattern would not qualify since 4 needs to appear at least 4 times to be considered significant. If no such pattern exists in the student's record, return -1 to indicate no significant completion patterns were found.
    

    """
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
