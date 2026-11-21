def f(a):
    """
    Design a transaction amount normalizer for a bank's fraud detection system that processes transaction amounts and converts them to standardized whole currency units. The function should accept a transaction amount as a string (including decimal values) and return the nearest whole currency unit as an integer for pattern analysis. When a transaction amount falls exactly halfway between two whole currency units, the system should round to the larger absolute value to ensure conservative fraud detection (e.g., $14.50 becomes 15 units, -$14.50 becomes -15 units). This standardization is crucial for comparing transaction patterns against historical spending data and identifying potential fraudulent activities. The normalized values will be used by the fraud detection algorithm to compare against established spending thresholds and patterns in the customer's profile. The function must handle both positive and negative transaction amounts, as both deposits and withdrawals need to be analyzed for suspicious activity.
    
    >>>f("10")
    10
    >>>f("15.3")
    15
    """
    from math import floor, ceil

    if a.count('.') == 1:
        # remove trailing zeros
        while (a[-1] == '0'):
            a = a[:-1]

    num = float(a)
    if a[-2:] == '.5':
        if num > 0:
            res = ceil(num)
        else:
            res = floor(num)
    elif len(a) > 0:
        res = int(round(num))
    else:
        res = 0

    return res

