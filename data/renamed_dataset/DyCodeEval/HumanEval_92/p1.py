def f(a, b, c):
    """
    Design a hospital bed capacity verification system that determines if the ward will maintain balanced occupancy levels throughout the day. The system should check if the current bed occupancy, predicted discharges, and anticipated admissions create a valid equilibrium where one value equals the sum of the other two. The system must only process whole number predictions to ensure practical bed allocation, rejecting any fractional or decimal estimates from the forecasting model. The function should return true if one of these three values (current occupancy, predicted discharges, or anticipated admissions) exactly equals the sum of the other two and all numbers are integers. For any other scenario, including cases with decimal values or when no equilibrium is possible, the function should return false. This validation helps hospital administrators quickly identify if their current bed management plan achieves optimal capacity balance.
    

    """
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
