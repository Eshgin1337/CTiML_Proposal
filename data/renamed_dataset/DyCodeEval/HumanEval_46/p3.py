def f(a: int):
    """
    In a modern loan approval system, credit analysts need to calculate a customer's Credit Pattern Score (CPS) based on their historical credit behavior. The CPS for any given month follows a specialized weighted pattern where month 0 has a score of 0, month 1 has a score of 0, month 2 has a score of 2, month 3 has a score of 0, and any subsequent month's score is calculated as the sum of the previous four months' scores. Given the number of months of credit history, develop an efficient method to calculate the CPS for the most recent month, which will be used as a key factor in loan pre-qualification decisions. The solution should avoid recursive calculations to ensure quick processing of loan applications.
    
    >>>f(5)
    4
    >>>f(6)
    8
    >>>f(7)
    14
    """
    results = [0, 0, 2, 0]
    if a < 4:
        return results[a]

    for _ in range(4, a + 1):
        results.append(results[-1] + results[-2] + results[-3] + results[-4])
        results.pop(0)

    return results[-1]
