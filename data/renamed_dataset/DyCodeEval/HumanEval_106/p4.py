def f(a):
    """
    Design a friend recommendation scoring system that generates weighted recommendation scores across different tiers of potential connections. The system takes a parameter a representing the number of recommendation tiers to analyze, and produces a list of a recommendation scores. For each tier i (starting from 1), calculate the recommendation score using one of two methods: if the tier number is even, multiply all mutual connection counts from 1 to i to generate the score; if the tier number is odd, sum all mutual interests from 1 to i. For example, with 5 tiers, the system should output scores like [1, 2, 6, 24, 15], where even-numbered tiers (2 and 4) use the multiplication method, and odd-numbered tiers (1, 3, and 5) use the summation method. This tiered scoring system helps prioritize friend recommendations based on both mutual connections and shared interests.
    

    """
    ret = []
    for i in range(1,a+1):
        if i%2 == 0:
            x = 1
            for j in range(1,i+1): x *= j
            ret += [x]
        else:
            x = 0
            for j in range(1,i+1): x += j
            ret += [x]
    return ret
