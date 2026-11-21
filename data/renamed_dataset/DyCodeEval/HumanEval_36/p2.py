def f(a: int):
    """
    In an adaptive math learning sequence, determine how many times the digit 7 occurs across all assigned practice problem numbers up to a, considering only problems that are multiples of either 11 or 13. The system uses this count to assess a student's pattern recognition skills and adjust their learning path accordingly.
    
    >>>f(50)
    0
    >>>f(78)
    2
    >>>f(79)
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
