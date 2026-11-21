def f(a):
    """Given a non-empty list of integers a. add the even elements that are at odd indices..


    Examples:
        f([4, 2, 6, 7]) ==> 2 
    """
    return sum([a[i] for i in range(1, len(a), 2) if a[i]%2 == 0])
