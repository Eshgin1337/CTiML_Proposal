def f(a):
    """
    In an automated essay grading system, you need to implement a text standardization function for processing student submissions. The function receives a segment of text and must transform each alphabetical character by reversing its case (lowercase to uppercase, or uppercase to lowercase) while preserving all non-alphabetical characters (numbers, punctuation, spaces) exactly as they appear. If the text segment contains no letters at all, the entire segment should be reversed instead. This standardization ensures consistent formatting across all student submissions before they enter the automated grading pipeline.
    

    """
    flg = 0
    idx = 0
    new_str = list(a)
    for i in a:
        if i.isalpha():
            new_str[idx] = i.swapcase()
            flg = 1
        idx += 1
    a = ""
    for i in new_str:
        a += i
    if flg == 0:
        return a[len(a)::-1]
    return a
