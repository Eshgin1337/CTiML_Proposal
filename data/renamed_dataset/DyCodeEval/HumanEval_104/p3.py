def f(a):
    """
    In a hospital's continuous patient monitoring system, you are given a series of vital sign readings represented as positive integers. Your task is to identify and sort all readings that contain only odd digits (1,3,5,7,9), as these particular patterns have been correlated with potential patient deterioration. The system needs to return these filtered readings in ascending order to help medical staff quickly identify concerning trends in patient health metrics. For example, readings like 135, 357, and 1159 would be included in the results, while readings containing any even digits would be excluded from the final analysis.
    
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
