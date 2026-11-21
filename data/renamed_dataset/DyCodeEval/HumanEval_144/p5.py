def f(e, g):
    """
    As a credit risk analyst, you need to develop a function that determines whether a loan applicant's debt burden falls within acceptable risk parameters. The function should evaluate if the product of the applicant's debt-to-income ratio and the bank's risk multiplier results in a whole number percentage, indicating a standardized risk threshold. Both the debt-to-income ratio and risk multiplier are expressed as fractions in the format "numerator/denominator" where both numbers are positive integers. The function should return True if the calculation yields a whole number and False otherwise, helping to standardize loan approval decisions. For example, a debt-to-income ratio of "1/5" with a risk multiplier of "5/1" would return True, while a ratio of "1/6" with a multiplier of "2/1" would return False.
    

    """
    a, b = e.split("/")
    c, d = g.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
