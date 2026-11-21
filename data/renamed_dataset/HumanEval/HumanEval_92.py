def f(a, b, c):
    '''
    Create a function that takes 3 numbers.
    Returns true if one of the numbers is equal to the sum of the other two, and all numbers are integers.
    Returns false in any other cases.
    
    Examples
    f(5, 2, 7) ➞ True
    
    f(3, 2, 2) ➞ False

    f(3, -2, 1) ➞ True
    
    f(3.6, -2.2, 2) ➞ False
  

    
    '''
    
    if isinstance(a,int) and isinstance(b,int) and isinstance(c,int):
        if (a+b==c) or (a+c==b) or (b+c==a):
            return True
        return False
    return False
