def f(a):
    """
    A hospital needs to develop a predictive model for bed occupancy patterns across multiple time periods. The model should generate forecasts for a consecutive time periods, where each period's prediction follows specific calculation rules based on its position in the sequence. For regular periods (odd-numbered), the forecast should be calculated as the sum of all numbers from 1 to that period number, representing gradual patient accumulation. For peak periods (even-numbered), the forecast should be calculated as the factorial of that period number, representing exponential patient flow increases. The period numbers start from 1, and the factorial calculation multiplies all numbers from 1 up to the given period number. The model should output these predictions as a list, where each element represents the forecasted bed occupancy for its corresponding period. For example, a forecast for 5 periods would output [1, 2, 6, 24, 15], where odd indices use summation and even indices use factorial calculations.
    

    """
    ret = []
    for i in range(1,a+1):
        if i%2 == 0:
            x = 1
            for j in range(1,i+1): x *= j
            ret += [x]
        else:
            x = 0
            for j in range(1,i+1): x += j
            ret += [x]
    return ret
