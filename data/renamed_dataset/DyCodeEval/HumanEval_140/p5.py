def f(a):
    """
    Given a student's essay submission text, standardize all single spaces with underscores and replace any sequence of multiple spaces with a single hyphen to ensure consistent formatting for the automated grading system.
    

    """
    new_text = ""
    i = 0
    start, end = 0, 0
    while i < len(a):
        if a[i] == " ":
            end += 1
        else:
            if end - start > 2:
                new_text += "-"+a[i]
            elif end - start > 0:
                new_text += "_"*(end - start)+a[i]
            else:
                new_text += a[i]
            start, end = i+1, i+1
        i+=1
    if end - start > 2:
        new_text += "-"
    elif end - start > 0:
        new_text += "_"
    return new_text
