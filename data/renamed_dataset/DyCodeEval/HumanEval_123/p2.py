def f(a):
    """
    In a busy emergency room, administrators need to analyze patient volume patterns to optimize staff scheduling. Starting with an initial count of a patients during a peak hour, they observe that patient volumes follow a predictable pattern: during normal periods, the patient count naturally halves, while during critical events (such as local emergencies or mass gatherings), the count unexpectedly triples and adds one more patient. This pattern continues until the ER returns to its baseline capacity of 1 patient per hour. To effectively allocate resources, administrators need to track only the irregular surge periods (represented by the tripling plus one pattern) in this sequence, as these require maximum staffing. Write a function that takes the initial peak patient count a and returns a sorted list of all surge-period patient counts, including the baseline count of 1. For instance, with an initial peak of 5 patients, the complete patient flow would be [5, 16, 8, 4, 2, 1], but the system should only track the surge counts [1, 5], sorted in ascending order.
    

    """
    if a%2==0:
        odd_collatz = [] 
    else:
        odd_collatz = [a]
    while a > 1:
        if a % 2 == 0:
            a = a/2
        else:
            a = a*3 + 1
            
        if a%2 == 1:
            odd_collatz.append(int(a))

    return sorted(odd_collatz)
