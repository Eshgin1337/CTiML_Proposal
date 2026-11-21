def f(a: int):
    """
    In a social network's friend recommendation system, determine how many potential friend recommendations out of a total recommendations contain the digit 7 in their engagement score, where only recommendations with either 11 or 13 mutual connections are considered. The engagement score represents the unique identifier assigned to each recommendation in the system's prioritization algorithm.
    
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
