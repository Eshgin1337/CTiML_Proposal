def f(a):
    """
    A bank needs to evaluate credit scores using a different scoring components, where each component combines payment history, credit utilization, and baseline behavior into a single metric. Each scoring component i is calculated using the formula: (credit utilization × payment history) - payment history + baseline, represented as i² - i + 1. The credit bureau requires identifying valid combinations of three different scoring components whose sum is divisible by 3 to ensure balanced risk assessment. Given the number of scoring components a, determine how many valid combinations of three different components (where components are selected in ascending order) satisfy the credit bureau's divisibility rule. For example, with 5 components, the system would generate component scores [1, 3, 7, 13, 21], and only one valid combination (1, 7, 13) would satisfy the requirement.
    

    """
    A = [i*i - i + 1 for i in range(1,a+1)]
    ans = []
    for i in range(a):
        for j in range(i+1,a):
            for k in range(j+1,a):
                if (A[i]+A[j]+A[k])%3 == 0:
                    ans += [(A[i],A[j],A[k])]
    return len(ans)
