def f(a: int):
    """Return the number of times the digit 7 appears in integers less than a which are divisible by 11 or 13.
    >>> f(50)
    0
    >>> f(78)
    2
    >>> f(79)
    3
    """
    ns = []
    for i in range(a):
        if i % 11 == 0 or i % 13 == 0:
            ns.append(i)
    s = ''.join(list(map(str, ns)))
    ans = 0
    for c in s:
        ans += (c == '7')
    return ans
