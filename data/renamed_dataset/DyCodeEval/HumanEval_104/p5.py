def f(a):
    """
    In a bank's credit assessment system, you need to analyze a list of historical credit scores to identify specific risk patterns. Your task is to extract and sort all credit scores that contain only odd digits (1,3,5,7,9) in ascending order, as these represent a particular risk category. For example, a credit score of 135 would be included in the output, while a score of 342 would not. This filtered and sorted list will be used to establish benchmarks for the bank's loan approval process.
    
    >>>f([15, 33, 1422, 1])
    [1, 15, 33]
    >>>f([152, 323, 1422, 10])
    []
    """
    odd_digit_elements = []
    for i in a:
        if all (int(c) % 2 == 1 for c in str(i)):
            odd_digit_elements.append(i)
    return sorted(odd_digit_elements)
