def f(a):
    """Given an integer. return a tuple that has the number of even and odd digits respectively.

     Example:
        f(-12) ==> (1, 1)
        f(123) ==> (1, 2)
    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
