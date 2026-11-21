def f(a):
    """
    Design a smart parking allocation system for a multi-story parking structure where each level's capacity follows a specific pattern. Starting with the ground floor that has a parking spaces, each subsequent level's capacity is determined by the following rule: if the previous level has an odd number of spaces, the next level will have the next odd number of spaces; if the previous level has an even number of spaces, the next level will have the next even number of spaces. Given a as the ground floor capacity, determine the parking capacity of each level in the structure, where the structure has a total levels. Return a list where each element represents the number of parking spaces on that level, with the first element being the ground floor capacity. This allocation pattern helps optimize space utilization based on typical traffic flow patterns and ensures efficient distribution of vehicles across levels.
    
    >>>f(3)
    [3, 5, 7]
    """
    return [a + 2*i for i in range(a)]
