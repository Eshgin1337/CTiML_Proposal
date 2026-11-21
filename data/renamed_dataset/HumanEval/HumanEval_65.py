def f(a, b):
    """Circular shift the digits of the integer a, shift the digits right by b
    and return the result as a string.
    If b > number of digits, return digits reversed.
    >>> f(12, 1)
    "21"
    >>> f(12, 2)
    "12"
    """
    s = str(a)
    if b > len(s):
        return s[::-1]
    else:
        return s[len(s) - b:] + s[:len(s) - b]
