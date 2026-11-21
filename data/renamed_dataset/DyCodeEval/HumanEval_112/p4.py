def f(a, b):
    """
    Given a patient's current medication list represented as a string of medication codes and a set of contraindicated medications also represented as a string of codes, develop a system to remove all contraindicated medications from the patient's list. After removal, verify if the remaining medication sequence creates a symmetrical dosing pattern (reads the same forward and backward), which is sometimes desired for certain treatment protocols. The system should output both the revised medication list and whether it forms a symmetrical pattern. For example, if a patient's medication list is "abcdedcba" and medications "ab" are contraindicated, the remaining medication sequence "cdedc" would be symmetrical, indicating a valid balanced dosing pattern.
    

    """
    a = ''.join([char for char in a if char not in b])
    return (a,a[::-1] == a)
