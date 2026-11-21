def f(a):
    """
    In a bank's fraud detection system, transaction pattern analysis requires generating a specialized sequence of risk scores called the TransactionRisk sequence. The sequence starts with a base risk score of 3 for the first checkpoint, and subsequent scores are calculated based on specific rules. For even-numbered checkpoints, the score is calculated as 1 plus half the checkpoint number, while for odd-numbered checkpoints, the score is the sum of the previous checkpoint's score, the score two checkpoints back, and the next checkpoint's score. This sequence helps establish fraud detection baselines by analyzing patterns across multiple transaction characteristics. Given a number of checkpoints a, the system needs to generate a list containing the first a + 1 risk scores of the TransactionRisk sequence to create a comprehensive fraud risk assessment baseline. The sequence follows the same mathematical properties as: TR(1) = 3, TR(a) = 1 + a/2 for even a, and TR(a) = TR(a-1) + TR(a-2) + TR(a+1) for odd a.
    

    """
    if a == 0:
        return [1]
    my_tri = [1, 3]
    for i in range(2, a + 1):
        if i % 2 == 0:
            my_tri.append(i / 2 + 1)
        else:
            my_tri.append(my_tri[i - 1] + my_tri[i - 2] + (i + 3) / 2)
    return my_tri
