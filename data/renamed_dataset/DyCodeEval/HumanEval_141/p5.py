def f(a):
    """
    Design a function that validates patient discharge summary filenames in the hospital's Electronic Health Records (EHR) system to ensure HIPAA-compliant documentation. The function should take a discharge summary filename as input and return 'Yes' if it meets the hospital's standardized naming convention, or 'No' if it violates any requirements. A valid discharge summary filename must meet all of the following criteria: it must begin with a letter (uppercase or lowercase), contain no more than three numeric characters for patient identifiers, include exactly one period separator, and end with one of the approved extensions ('txt', 'exe', or 'dll') for system compatibility. The portion of the filename before the period must not be empty, as it contains essential patient identification information. These naming conventions are critical for maintaining organized patient records and ensuring efficient retrieval of discharge documentation for readmission risk assessment.
    

    """
    suf = ['txt', 'exe', 'dll']
    lst = a.split(sep='.')
    if len(lst) != 2:
        return 'No'
    if not lst[1] in suf:
        return 'No'
    if len(lst[0]) == 0:
        return 'No'
    if not lst[0][0].isalpha():
        return 'No'
    t = len([x for x in lst[0] if x.isdigit()])
    if t > 3:
        return 'No'
    return 'Yes'
