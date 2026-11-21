def f(a):
    """
    Design a function that validates the naming format of bank transaction security log files to ensure compatibility with the fraud detection system. The function should accept a string representing the security log filename and return 'Yes' if it meets the bank's strict naming requirements, or 'No' if it violates any rules. A valid security log filename must satisfy all of the following criteria: it must begin with a letter (uppercase or lowercase), contain no more than three numerical digits throughout the name, include exactly one period character, and end with one of the approved extensions ('txt', 'exe', or 'dll'). The portion of the filename before the period must not be empty, as this contains critical metadata about the transaction batch being analyzed. This naming convention ensures proper processing by the automated fraud detection system and maintains regulatory compliance standards for security log management.
    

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
