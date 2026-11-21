def f(a, b):
    """
    As a fraud detection analyst, you need to calculate the central tendency of a sequence of suspicious credit card transactions identified by their transaction IDs. Given a starting transaction ID (a) and ending transaction ID (b), compute the average of all transaction IDs in this sequence, rounded to the nearest whole number, and convert it to binary format for pattern matching. This binary value will be used to cross-reference against known fraud patterns in the database. If the starting transaction ID is greater than the ending transaction ID, indicating an invalid sequence, return -1 to flag the error. The binary output will be used by the fraud detection system to identify similar transaction patterns in historical fraud cases.
    

    """
    if b < a:
        return -1
    summation = 0
    for i in range(a, b+1):
        summation += i
    return bin(round(summation/(b - a + 1)))
