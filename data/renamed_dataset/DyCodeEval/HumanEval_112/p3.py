def f(a, b):
    """
    Given a delivery route sequence and a list of blocked route segments, develop a system to determine if the remaining viable route allows for a bidirectional delivery pattern. The route sequence is represented as a string where each character represents a unique delivery checkpoint, while blocked segments are provided as characters in a separate string. After removing all blocked segments from the original route, determine if the remaining route sequence can be traversed in both forward and reverse directions identically. Return both the modified route sequence and a boolean indicating whether the route is bidirectionally traversable.
    

    """
    a = ''.join([char for char in a if char not in b])
    return (a,a[::-1] == a)
