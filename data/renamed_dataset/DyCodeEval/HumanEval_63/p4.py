def f(a: int):
    """
    In a hospital's patient monitoring system, readmission risk is calculated using a specialized pattern analysis called ReadRisk that examines previous hospital visits. For any given patient, ReadRisk(0) and ReadRisk(1) have baseline values of 0, ReadRisk(2) equals 1, and for any subsequent visit a, the risk score ReadRisk(a) is computed by combining risk factors from the three most recent visits as ReadRisk(a-1) + ReadRisk(a-2) + ReadRisk(a-3). Given a patient's visit number a, calculate their current ReadRisk score to determine their likelihood of future readmission.
    
    >>>f(1)
    0
    >>>f(5)
    4
    >>>f(8)
    24
    """
    if a == 0:
        return 0
    if a == 1:
        return 0
    if a == 2:
        return 1
    return f(a - 1) + f(a - 2) + f(a - 3)
