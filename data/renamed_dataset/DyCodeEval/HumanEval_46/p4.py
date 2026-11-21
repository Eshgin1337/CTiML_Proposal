def f(a: int):
    """
    In a hospital's readmission risk assessment system, each patient's risk score is calculated based on their previous hospital visits using a specialized formula called the Sequential Risk Pattern (SRP). The SRP follows these initialization values: 0 for no visits, 0 for one visit, 2 for two visits, and 0 for three visits. For any subsequent visit a, the risk score is calculated by combining the risk scores of the four most recent previous visits (a-1, a-2, a-3, and a-4). Given a patient's visit number a, develop an efficient algorithm to calculate their current SRP score without using recursion.
    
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
