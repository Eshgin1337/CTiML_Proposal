def f(e, g):
    """
    As part of a bank's credit risk assessment system, you need to develop a function that determines if a loan category's risk calculation yields a whole number coefficient. The function analyzes two inputs: the historical loan repayment success rate and the bank's risk multiplier factor, both expressed as fractions in the format "numerator/denominator". The function should return True if multiplying these fractions results in a whole number, and False otherwise. For example, if a loan category has a repayment success rate of "1/5" and a risk multiplier of "5/1", the function would return True as the result is 1, while a success rate of "1/6" with a risk multiplier of "2/1" would return False. You can assume all inputs are valid fractions with positive whole numbers and non-zero denominators.
    

    """
    a, b = e.split("/")
    c, d = g.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
