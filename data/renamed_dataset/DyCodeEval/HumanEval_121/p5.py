def f(a):
    """
    Given a sequence of transaction amounts from alternating banking channels, calculate the total sum of suspicious transactions (represented by odd-valued amounts) that occurred specifically through high-risk channels (even-positioned entries). The transaction amounts are non-empty, and high-risk channels are represented by even-positioned entries in the sequence, where position counting starts at zero.
    

    """
    return sum([x for idx, x in enumerate(a) if idx%2==0 and x%2==1])
