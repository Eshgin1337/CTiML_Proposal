def f(a, b):
    """
    As a transit maintenance supervisor, you need to calculate the optimal service bay number for a batch of vehicles requiring inspection. Given the starting vehicle ID (a) and ending vehicle ID (b) in your maintenance sequence, determine the ideal service bay by finding the average of all consecutive vehicle IDs in the range and rounding to the nearest whole number. The system uses binary identification for service bays, so convert your result to binary format. If the starting vehicle ID is greater than the ending ID, return -1 to indicate an invalid sequence. This calculation helps assign the most centrally-located service bay to minimize vehicle movement within the maintenance facility.
    

    """
    if b < a:
        return -1
    summation = 0
    for i in range(a, b+1):
        summation += i
    return bin(round(summation/(b - a + 1)))
