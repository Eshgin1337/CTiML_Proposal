def f(a):
    """You are given a list of numbers.
    You need to return the sum of squared numbers in the given list,
    round each element in the list to the upper int(Ceiling) first.
    Examples:
    For a = [1,2,3] the output should be 14
    For a = [1,4,9] the output should be 98
    For a = [1,3,5,7] the output should be 84
    For a = [1.4,4.2,0] the output should be 29
    For a = [-2.4,1,1] the output should be 6
    

    """
    import math
    squared = 0
    for i in a:
        squared += math.ceil(i)**2
    return squared
