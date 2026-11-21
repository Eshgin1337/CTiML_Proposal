def f(a):
    """
    As part of a credit card fraud detection system, analyze a sequence of transaction amounts from a single credit card to determine if they follow a natural spending progression. The system should verify if the transaction amounts are in ascending order, which is typical of legitimate spending patterns. If any transaction amount appears more than twice in the sequence, flag it as potentially fraudulent. The system should only process whole dollar amounts and ignore any transactions with negative values. The detection system should return True for naturally progressing or single-occurrence transaction patterns, and False for sequences that are either out of order or contain suspicious repetitive charges.
    

    """
    count_digit = dict([(i, 0) for i in a])
    for i in a:
        count_digit[i]+=1 
    if any(count_digit[i] > 2 for i in a):
        return False
    if all(a[i-1] <= a[i] for i in range(1, len(a))):
        return True
    else:
        return False
    
    
