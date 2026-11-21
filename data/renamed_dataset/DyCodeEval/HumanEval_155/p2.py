def f(a):
    """
    As part of a credit card fraud detection system, analyze a transaction amount and determine how many even and odd digits it contains. The system needs to return a pair of values representing the count of even and odd digits in the transaction amount, as certain digit patterns may indicate suspicious activity. Negative transaction amounts (such as refunds) should also be analyzed in the same way, ignoring the negative sign.
    

    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
