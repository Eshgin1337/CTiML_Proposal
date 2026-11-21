def f(a):
    """
    Given a user's profile text, convert all single spaces to underscores and any sequence of multiple spaces to a single dash to create URL-friendly profile links for the social network's recommendation system.
    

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
