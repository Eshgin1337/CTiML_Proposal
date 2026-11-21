def f(e, g):
    """Your task is to implement a function that will simplify the expression
    e * g. The function returns True if e * g evaluates to a whole number and False
    otherwise. Both e and g, are string representation of a fraction, and have the following format,
    <numerator>/<denominator> where both numerator and denominator are positive whole numbers.

    You can assume that e, and g are valid fractions, and do not have zero as denominator.

    f("1/5", "5/1") = True
    f("1/6", "2/1") = False
    f("7/10", "10/2") = False
    """
    a, b = e.split("/")
    c, d = g.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
