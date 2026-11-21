def f(a):
    """
    In a hospital's medication tracking system, you are given a list of drug identification codes used for patient prescriptions. Your task is to identify and sort all medication codes that contain only odd digits in their identification numbers, as these medications follow a special protocol for potential drug interaction monitoring. The system requires these specific codes to be arranged in ascending order for efficient analysis and patient safety protocols. This filtered and sorted list will help healthcare providers quickly identify medications requiring additional interaction checks according to the hospital's safety guidelines.
    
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
