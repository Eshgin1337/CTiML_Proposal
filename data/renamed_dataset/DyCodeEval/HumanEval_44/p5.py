def f(a: int, b: int):
    """
    In a healthcare facility's medication tracking system, patient dose data needs to be converted between different monitoring formats for cross-departmental compatibility. Given the total number of doses taken by a patient during the current tracking period, convert this number into the facility's standardized tracking format as specified by the department's base number system. The converted value must be expressed as a string to maintain consistent record-keeping across all medical monitoring equipment. The department's base system will always be less than 10 to align with weekly and monthly tracking cycles.
    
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
