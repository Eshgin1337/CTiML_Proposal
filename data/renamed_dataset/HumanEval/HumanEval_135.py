def f(a):
    """Create a function which returns the largest index of an element which
    is not greater than or equal to the element immediately preceding it. If
    no such element exists then return -1. The given array will not contain
    duplicate values.

    Examples:
    f([1,2,4,3,5]) = 3
    f([1,2,3]) = -1
    """
    ind=-1
    i=1
    while i<len(a):
      if a[i]<a[i-1]:
        ind=i
      i+=1
    return ind
