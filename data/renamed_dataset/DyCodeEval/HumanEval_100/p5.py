def f(a):
    """
    A delivery fleet management system needs to organize delivery routes into priority tiers, starting with a initial routes in the highest priority tier. For each subsequent tier, the number of routes must follow a specific pattern: if the previous tier had an odd number of routes, the next tier will have the next odd number of routes; if the previous tier had an even number of routes, the next tier will have the next even number of routes. This organization continues for a tiers total, creating a hierarchical structure that optimizes route distribution. The system needs to determine the number of delivery routes that should be assigned to each tier level, starting from the top priority tier down to the lowest tier. The goal is to return a list where each element represents the number of routes in that particular tier, with the first element corresponding to the highest priority tier. This tiered organization helps in systematically managing delivery capacity and resource allocation across different service areas.
    
    >>>f(3)
    [3, 5, 7]
    """
    return [a + 2*i for i in range(a)]
