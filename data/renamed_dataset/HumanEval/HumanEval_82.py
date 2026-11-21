def f(a):
    """Write a function that takes a string and returns True if the string
    length is a prime number or False otherwise
    Examples
    f('Hello') == True
    f('abcdcba') == True
    f('kittens') == True
    f('orange') == False
    """
    l = len(a)
    if l == 0 or l == 1:
        return False
    for i in range(2, l):
        if l % i == 0:
            return False
    return True
