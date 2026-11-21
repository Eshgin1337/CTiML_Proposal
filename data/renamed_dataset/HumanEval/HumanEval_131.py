def f(a):
    """Given a positive integer a, return the product of the odd digits.
    Return 0 if all digits are even.
    For example:
    f(1)  == 1
    f(4)  == 0
    f(235) == 15
    """
    product = 1
    odd_count = 0
    for digit in str(a):
        int_digit = int(digit)
        if int_digit%2 == 1:
            product= product*int_digit
            odd_count+=1
    if odd_count ==0:
        return 0
    else:
        return product
