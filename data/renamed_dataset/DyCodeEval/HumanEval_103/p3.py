def f(a, b):
    """
    As a fraud analyst, you need to calculate the midpoint transaction ID of a suspicious sequence to identify the central point of fraudulent activity. Given a starting transaction ID (a) and ending transaction ID (b) of a suspicious sequence, compute the average of all transaction IDs in that range (inclusive of both a and b), round it to the nearest whole number, and convert it to binary format for the fraud detection system. If the starting ID is greater than the ending ID, indicating an invalid sequence, return -1 to flag the error. The binary representation of this central transaction ID will be used to cross-reference against known fraud pattern databases.
    

    """
    if b < a:
        return -1
    summation = 0
    for i in range(a, b+1):
        summation += i
    return bin(round(summation/(b - a + 1)))
