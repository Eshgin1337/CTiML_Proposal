def f(a):
    """
    Given a string a, replace all spaces in it with underscores, 
    and if a string has more than 2 consecutive spaces, 
    then replace all consecutive spaces with - 
    
    f("Example") == "Example"
    f("Example 1") == "Example_1"
    f(" Example 2") == "_Example_2"
    f(" Example   3") == "_Example-3"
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
