def f(a: int, b: int):
    """
    In a hospital network that uses multiple legacy database systems, medical record numbers need to be converted between different numerical formats for cross-department compatibility. Given a patient's medical record number and the required numerical base format of the receiving department's system, convert the record number to its equivalent representation in the new base format. The target base format will always be less than 10 to maintain compatibility with older medical record systems. Return the converted medical record number as a string to ensure proper display across all hospital information systems.
    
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
