def f(a, b):
    """
    In a hospital's data processing system, patient Medical Record Numbers (MRNs) need to be transformed for HIPAA compliance by performing a circular right shift of their digits. Given a patient's MRN and a standardized shift value, create the transformed identifier by shifting the digits right by the specified amount. If the shift value exceeds the number of digits in the MRN, return the digits in reverse order as the transformed identifier.
    
    >>>f(12, 1)
    "21"
    >>>f(12, 2)
    "12"
    """
    s = str(a)
    if b > len(s):
        return s[::-1]
    else:
        return s[len(s) - b:] + s[:len(s) - b]
