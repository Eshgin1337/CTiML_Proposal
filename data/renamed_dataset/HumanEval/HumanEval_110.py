def f(a, b):
    """In this problem, you will implement a function that takes two lists of numbers,
    and determines whether it is possible to perform an exchange of elements
    between them to make a a list of only even numbers.
    There is no limit on the number of exchanged elements between a and b.
    If it is possible to exchange elements between the a and b to make
    all the elements of a to be even, return "YES".
    Otherwise, return "NO".
    For example:
    f([1, 2, 3, 4], [1, 2, 3, 4]) => "YES"
    f([1, 2, 3, 4], [1, 5, 3, 4]) => "NO"
    It is assumed that the input lists will be non-empty.
    """
    odd = 0
    even = 0
    for i in a:
        if i%2 == 1:
            odd += 1
    for i in b:
        if i%2 == 0:
            even += 1
    if even >= odd:
        return "YES"
    return "NO"
            
