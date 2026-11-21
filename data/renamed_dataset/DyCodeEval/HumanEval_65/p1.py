def f(a, b):
    """
    Given a delivery route identifier number, create an adjusted route code by shifting its digits to the right based on the required time slot adjustments for peak traffic optimization. The shift value represents how many positions each digit should move right in the sequence, with digits wrapping around to the start when reaching the end. If the requested shift amount exceeds the total number of digits in the route identifier, return the digits in reverse order to indicate a complete route reversal.
    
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
