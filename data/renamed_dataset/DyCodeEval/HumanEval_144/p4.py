def f(e, g):
    """
    As part of a bank's automated loan approval system, you need to develop a function that determines if an applicant's risk assessment yields a whole number coefficient. The function takes two parameters: the applicant's debt-to-income ratio and the bank's loan assessment multiplier, both expressed as fractions in the format "numerator/denominator" where both numbers are positive integers. The function should return True if the product of these fractions results in a whole number, indicating a clear risk threshold, and False otherwise. For example, a debt-to-income ratio of "1/5" multiplied by a loan assessment multiplier of "5/1" would return True, while "1/6" multiplied by "2/1" would return False. This evaluation helps determine if the applicant falls into a standardized risk category for loan processing.
    

    """
    a, b = e.split("/")
    c, d = g.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
