def f(a):
    """Everyone knows Fibonacci sequence, it was studied deeply by mathematicians in 
    the last couple centuries. However, what people don't know is Tribonacci sequence.
    Tribonacci sequence is defined by the recurrence:
    f(1) = 3
    f(a) = 1 + a / 2, if a is even.
    f(a) =  f(a - 1) + f(a - 2) + f(a + 1), if a is odd.
    For example:
    f(2) = 1 + (2 / 2) = 2
    f(4) = 3
    f(3) = f(2) + f(1) + f(4)
           = 2 + 3 + 3 = 8 
    You are given a non-negative integer number a, you have to a return a list of the 
    first a + 1 numbers of the Tribonacci sequence.
    Examples:
    f(3) = [1, 3, 2, 8]
    """
    if a == 0:
        return [1]
    my_tri = [1, 3]
    for i in range(2, a + 1):
        if i % 2 == 0:
            my_tri.append(i / 2 + 1)
        else:
            my_tri.append(my_tri[i - 1] + my_tri[i - 2] + (i + 3) / 2)
    return my_tri
