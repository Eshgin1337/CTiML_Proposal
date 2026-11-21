def f(a):
    '''
    You are given a non-empty list of positive integers. Return the greatest integer that is greater than 
    zero, and has a frequency greater than or equal to the value of the integer itself. 
    The frequency of an integer is the number of times it appears in the list.
    If no such a value exist, return -1.
    Examples:
        f([4, 1, 2, 2, 3, 1]) == 2
        f([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
        f([5, 5, 4, 4, 4]) == -1
    '''
    frq = [0] * (max(a) + 1)
    for i in a:
        frq[i] += 1;

    ans = -1
    for i in range(1, len(frq)):
        if frq[i] >= i:
            ans = i
    
    return ans
