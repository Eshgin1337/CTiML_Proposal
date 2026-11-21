def f(a,b):
    '''
    Write a function that returns True if the object a will fly, and False otherwise.
    The object a will fly if it's balanced (it is a palindromic list) and the sum of its elements is less than or equal the maximum possible weight b.

    Example:
    f([1, 2], 5) ➞ False 
    # 1+2 is less than the maximum possible weight, but it's unbalanced.

    f([3, 2, 3], 1) ➞ False
    # it's balanced, but 3+2+3 is more than the maximum possible weight.

    f([3, 2, 3], 9) ➞ True
    # 3+2+3 is less than the maximum possible weight, and it's balanced.

    f([3], 5) ➞ True
    # 3 is less than the maximum possible weight, and it's balanced.
    '''
    if sum(a) > b:
        return False

    i, j = 0, len(a)-1
    while i<j:
        if a[i] != a[j]:
            return False
        i+=1
        j-=1
    return True
