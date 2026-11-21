def f(a: int, b: int):
    """
    As part of a mathematics assessment module on number systems, develop a function that converts a student's numerical answer into a different number base to evaluate their understanding of numerical representations. The function should take the student's input number and convert it to a specified target base between 2 and 9. The converted result must be returned as a string to match the standard format used in the automated grading system. This conversion tool will help identify whether students can correctly interpret and work with different number systems, a crucial skill in computer science and mathematics education.
    
    >>>f(8, 3)
    '22'
    >>>f(8, 2)
    '1000'
    >>>f(7, 2)
    '111'
    """
    ret = ""
    while a > 0:
        ret = str(a % b) + ret
        a //= b
    return ret
