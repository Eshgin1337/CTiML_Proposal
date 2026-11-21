def f(a):
    """
    Determine if a flagged transaction amount can be decomposed into exactly 4 even-valued legitimate transactions as part of the bank's fraud detection protocol.
    

    """
    return a%2 == 0 and a >= 8
