def f(a: int):
    """
    In a ride-sharing fleet management system with vehicle IDs from 1 to a, determine how many times the digit 7 appears across all vehicle IDs that are designated for special carpooling routes (IDs divisible by either 11 or 13). These vehicles with 7 in their IDs are specifically tracked for high-density traffic zone assignments.
    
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
