def f(a):
    '''
    Given a list of numbers, return whether or not they are sorted
    in ascending order. If list has more than 1 duplicate of the same
    number, return False. Assume no negative numbers and only integers.

    Examples
    f([5]) ➞ True
    f([1, 2, 3, 4, 5]) ➞ True
    f([1, 3, 2, 4, 5]) ➞ False
    f([1, 2, 3, 4, 5, 6]) ➞ True
    f([1, 2, 3, 4, 5, 6, 7]) ➞ True
    f([1, 3, 2, 4, 5, 6, 7]) ➞ False
    f([1, 2, 2, 3, 3, 4]) ➞ True
    f([1, 2, 2, 2, 3, 4]) ➞ False
    '''
    count_digit = dict([(i, 0) for i in a])
    for i in a:
        count_digit[i]+=1 
    if any(count_digit[i] > 2 for i in a):
        return False
    if all(a[i-1] <= a[i] for i in range(1, len(a))):
        return True
    else:
        return False
    
    
