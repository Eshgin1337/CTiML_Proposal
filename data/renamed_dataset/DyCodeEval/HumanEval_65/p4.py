def f(a, b):
    """
    As part of a healthcare system data migration, patient identification numbers need to be reformatted by circular shifting their digits to the right according to a standardization value. Given a patient ID number and a shift value, perform a circular right shift on the ID's digits and return the reformatted ID as a string. If the shift value exceeds the number of digits in the patient ID, return the ID with its digits in reverse order.
    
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
