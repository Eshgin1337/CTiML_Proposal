def f(a: list):
    """
    Determine if a patient's sequential drug concentration measurements show a consistent pattern of either increasing or decreasing over time to assess proper medication metabolism. The concentration values must either consistently rise or consistently fall (allowing for equal consecutive values) to indicate normal drug absorption and clearance patterns. Return True if the pattern is consistently increasing or consistently decreasing, and False otherwise.
    
    >>>f([1, 2, 4, 20])
    True
    >>>f([1, 20, 4, 10])
    False
    >>>f([4, 1, 0, -10])
    True
    """
    if a == sorted(a) or a == sorted(a, reverse=True):
        return True
    return False
