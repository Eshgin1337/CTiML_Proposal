def f(a, b):
    """
    As part of the bank's fraud detection system, implement a security transformation algorithm that rotates the digits of a transaction ID number based on a security rotation factor. The algorithm should shift the digits of the transaction ID to the right by the specified rotation factor, with a complete digit reversal occurring if the rotation factor exceeds the number of digits in the ID. This transformed ID must be returned as a string and will be used for pattern-based verification in the fraud detection process.
    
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
